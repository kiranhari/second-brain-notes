# Ch8 — CustomerJoinService (simplified pseudocode)

Reconstructed from the architectural description in section 8.3.7 (the book does not
print a full code listing for this service — only the design in figure 8.15). This is a
simplified, runnable-shape version of the Kafka Streams DSL pipeline: rekey
Transactions by customer, aggregate them into a table, then do a table-to-table join
against the Profiles table.

```java
public class CustomerJoinService {

    public static void main(String[] args) {
        Properties props = new Properties();
        props.put(StreamsConfig.APPLICATION_ID_CONFIG, "customer-join-service");
        props.put(StreamsConfig.BOOTSTRAP_SERVERS_CONFIG, "localhost:9092");
        props.put(StreamsConfig.PROCESSING_GUARANTEE_CONFIG, StreamsConfig.EXACTLY_ONCE_V2);

        StreamsBuilder builder = new StreamsBuilder();

        // 1. Transactions arrive keyed by transactionId; rekey to clientId
        //    so matching events land on the same task as Profiles.
        KStream<String, Transaction> transactions = builder
            .stream("Transactions")
            .selectKey((txId, tx) -> tx.getClientId());

        // 2. Aggregate transactions per customer into a KTable, backed by
        //    a state store + changelog topic (Transactions-aggregated-changelog).
        KTable<String, TransactionAggregate> aggregatedTransactions = transactions
            .groupByKey()
            .aggregate(
                TransactionAggregate::new,
                (clientId, tx, agg) -> agg.update(tx),
                Materialized.<String, TransactionAggregate, KeyValueStore<Bytes, byte[]>>
                    as("transactions-aggregated-store")
            );

        // 3. Profiles is already a table (latest profile per customerId),
        //    backed by its own state store + changelog (Profiles-changelog).
        KTable<String, Profile> profiles = builder.table("Profiles");

        // 4. Table-to-table join: no window needed, and an update on EITHER
        //    side (new transaction aggregate OR new profile data) produces
        //    a fresh Customer360-enriched record — this is exactly the
        //    "always current" property a stream-table join could not give.
        KTable<String, Customer360> enriched = aggregatedTransactions.join(
            profiles,
            (txAgg, profile) -> Customer360.from(txAgg, profile)
        );

        enriched.toStream().to("Customer360-enriched");

        KafkaStreams streams = new KafkaStreams(builder.build(), props);
        streams.start();
        Runtime.getRuntime().addShutdownHook(new Thread(streams::close));
    }
}
```

## Why each step exists
- **`selectKey`** creates an implicit repartition topic (`Transactions-repartitioned`
  in the book's figure 8.15) so `clientId`-keyed transactions co-partition with
  `Profiles`, which is already keyed by customer ID.
- **`aggregate` on a `KStream`** always produces a `KTable` — this is the only way
  to turn "many transaction events" into "one current value per customer" before
  the join.
- **Table-to-table join, not stream-table** — a stream-table join only fires when a
  *new stream event* arrives; a bare profile update would silently never reach
  `Customer360-enriched`. Making the transaction side a table too means both
  sides can independently trigger a fresh join result.

## Self-check (shortcut noted)
shortcut: this omits SerDes config, the `TransactionAggregate`/`Customer360`
POJOs, and error handling for malformed records — upgrade when wiring this into
an actual Spring Boot app, per 8.3 ("a practical approach is to build the
application using the Spring Boot framework"). The join/aggregate wiring above
is the part the chapter actually specifies and is complete as shown.
