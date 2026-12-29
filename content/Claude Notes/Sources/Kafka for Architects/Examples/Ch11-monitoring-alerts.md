---
title: "Ch11 Worked Example — Prometheus alert rules for the chapter's critical metrics"
tags: [book-notes, kafka, monitoring, example]
---

# Worked example: Prometheus alerting rules for Chapter 11's critical metrics

Source: [[Chapter 11 - Operating Kafka]], sections 11.2.2 (Kafka monitoring objects) and 11.2.4 (Monitoring stacks and tools).

The chapter names five metrics as the highest-signal ones across the host, JVM, and Kafka-specific layers: free disk space (<15% remaining), GC pause duration, under-replicated/offline partitions, consumer lag, and any write to a dead-letter topic. Below is a runnable Prometheus rules file implementing alerts for each, assuming metrics are already being scraped via a JMX exporter (broker-side) and a consumer-lag exporter (e.g., Kafka Exporter or `kafka-lag-exporter`, since plain JMX does not expose consumer group lag — see the chapter's community-perspective section).

```yaml
groups:
  - name: kafka-chapter11-critical-alerts
    rules:
      # Host-level: free disk space (11.2.2) -- the single most critical host metric
      - alert: KafkaBrokerDiskSpaceLow
        expr: (node_filesystem_avail_bytes{mountpoint="/var/lib/kafka"} / node_filesystem_size_bytes{mountpoint="/var/lib/kafka"}) < 0.15
        for: 5m
        labels:
          severity: critical
        annotations:
          summary: "Kafka broker {{ $labels.instance }} has less than 15% disk free"
          description: "Free disk space below the chapter's 15% threshold. Kafka stores all messages as immutable log files; exhaustion causes complete broker failure."

      # JVM-level: GC pause duration (11.2.2) -- the single most critical JVM metric
      - alert: KafkaBrokerGCPauseHigh
        expr: increase(jvm_gc_pause_seconds_sum[5m]) / increase(jvm_gc_pause_seconds_count[5m]) > 0.5
        for: 5m
        labels:
          severity: warning
        annotations:
          summary: "Kafka broker {{ $labels.instance }} average GC pause exceeds 500ms"
          description: "Long GC pauses directly affect responsiveness and can cascade into producer timeouts, ISR shrinkage, and consumer lag."

      # Kafka-specific: under-replicated / offline partitions (11.2.2)
      - alert: KafkaUnderReplicatedPartitions
        expr: kafka_server_replicamanager_underreplicatedpartitions > 0
        for: 2m
        labels:
          severity: critical
        annotations:
          summary: "Kafka cluster has under-replicated partitions"
          description: "Key indicator of replication health and durability risk; investigate ISR shrinkage or a down broker."

      - alert: KafkaOfflinePartitions
        expr: kafka_controller_kafkacontroller_offlinepartitionscount > 0
        for: 1m
        labels:
          severity: critical
        annotations:
          summary: "Kafka cluster has offline partitions"
          description: "Producers cannot write to offline partitions. Immediate investigation required."

      # Kafka-specific: consumer lag (11.2.2) -- requires a dedicated lag exporter, not plain JMX
      - alert: KafkaConsumerGroupLagHigh
        expr: kafka_consumergroup_lag > 10000
        for: 10m
        labels:
          severity: warning
        annotations:
          summary: "Consumer group {{ $labels.consumergroup }} lag exceeds 10000 on {{ $labels.topic }}"
          description: "Early sign of consumer overload or application inefficiency (11.2.2)."

      # Kafka-specific: dead-letter topic writes (11.2.2) -- must alert immediately, per the book
      - alert: KafkaDeadLetterTopicWrite
        expr: increase(kafka_topic_partition_current_offset{topic=~".*-dlt"}[1m]) > 0
        for: 0m
        labels:
          severity: critical
        annotations:
          summary: "Message written to dead-letter topic {{ $labels.topic }}"
          description: "Per the chapter: failure to monitor the DLT can cause silent, indefinite message loss. Alert fires on any new DLT message, with no delay."
```

## Notes on adapting this
- Metric names (`kafka_server_replicamanager_underreplicatedpartitions`, `kafka_controller_kafkacontroller_offlinepartitionscount`) match the standard Kafka JMX MBean names as exposed by the Prometheus JMX exporter's default mapping; verify against your own exporter config, since exporter defaults can rename or drop metrics (see the chapter's community-perspective section on exporter over-collection).
- `kafka_consumergroup_lag` assumes a separate consumer-lag exporter is deployed (Kafka Exporter or `kafka-lag-exporter`) — broker-side JMX metrics alone do not expose consumer group lag.
- The dead-letter-topic rule assumes a naming convention (`*-dlt` suffix); adjust the regex to match your actual DLT naming scheme.
