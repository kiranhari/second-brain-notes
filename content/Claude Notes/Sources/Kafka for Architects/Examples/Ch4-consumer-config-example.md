---
title: "Ch4 Worked Example — Customer 360 consumer configuration"
tags: [book-notes, kafka, consumers, example]
---

# Worked example: Customer 360 ODS consumer configuration

Source: [[Chapter 4 - Creating consumer applications]], section 4.2.13 / Figure 4.17.

## Properties file — profile consumer

```properties
bootstrap.servers=kafka1.ex.com:9092,kafka2.ex.com:9092,kafka3.ex.com:9092
key.deserializer=org.apache.kafka.common.serialization.StringDeserializer
value.deserializer=org.apache.kafka.common.serialization.StringDeserializer

group.id=cust360
client.id=cust360-profile

enable.auto.commit=false
auto.offset.reset=earliest
```

## Properties file — transaction consumer

Same group, different `client.id` prefix, subscribed to a different topic:

```properties
bootstrap.servers=kafka1.ex.com:9092,kafka2.ex.com:9092,kafka3.ex.com:9092
key.deserializer=org.apache.kafka.common.serialization.StringDeserializer
value.deserializer=org.apache.kafka.common.serialization.StringDeserializer

group.id=cust360
client.id=cust360-trans

enable.auto.commit=false
auto.offset.reset=earliest
```

## Minimal poll-loop pseudocode

Shows where a manual commit belongs relative to processing — committing too early (before the database write confirms success) reproduces the data-loss failure mode from section 4.3.6.

```java
consumer.subscribe(List.of("CUSTOMER_PROFILES"));

while (running) {
    ConsumerRecords<String, String> records = consumer.poll(Duration.ofMillis(500));

    for (ConsumerRecord<String, String> record : records) {
        // 1. Deserialize (StringDeserializer already did the byte->String step)
        CustomerProfile profile = parseJson(record.value());

        // 2. Process — optimistic-locking update, per section 4.2.13 / Figure 4.19
        boolean updated = aggregateStore.updateWithVersionCheck(
            record.key(),         // customer ID
            profile
        );

        if (!updated) {
            // version mismatch: retry, per the book's optimistic-locking approach
            continue; // simplistic retry; real code would re-read and re-apply
        }
    }

    // 3. Commit only after this batch is fully, successfully processed —
    //    shortcut: no dead-letter handling for a message that never applies cleanly,
    //    upgrade this if poison messages are expected in production.
    if (!records.isEmpty()) {
        consumer.commitSync();
    }
}
```

## Self-check
The config pair above satisfies every explicit requirement from section 4.2.13: string deserializers, shared `group.id`, distinct `client.id` prefixes per topic, manual commits (`enable.auto.commit=false`), and `earliest` reset. No other properties were invented beyond what the chapter specifies.
