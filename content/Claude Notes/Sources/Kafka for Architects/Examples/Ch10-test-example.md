# Ch10-test-example.md

Worked, runnable-shape test code for `ProfileService`, following the two
testing layers the chapter describes for producers: a mocked unit test
(Figure 10.6) and a Testcontainers-based integration test (Figure 10.11).
Written in Java/JUnit 5/Mockito/Testcontainers, matching the book's stack.

## Layer 1 — Unit test with a mocked producer (section 10.3.1, Figure 10.6)

No Kafka cluster involved. The test invokes `ProfileService` directly and
verifies the mocked `KafkaProducer` was called with the expected topic,
key, and value.

```java
@ExtendWith(MockitoExtension.class)
class ProfileServiceUnitTest {

    @Mock
    private KafkaProducer<String, ProfileUpdated> kafkaProducer;

    @InjectMocks
    private ProfileService profileService;

    @Test
    void updateProfile_publishesProfileUpdatedEvent() {
        // Arrange
        var input = new ProfileUpdateRequest("cust-123", "new@example.com");

        // Act
        profileService.updateProfile(input);

        // Assert — inspect the side effect (producer invocation), not a real send
        ArgumentCaptor<ProducerRecord<String, ProfileUpdated>> captor =
                ArgumentCaptor.forClass(ProducerRecord.class);
        verify(kafkaProducer).send(captor.capture());

        ProducerRecord<String, ProfileUpdated> record = captor.getValue();
        assertEquals("profiles", record.topic());
        assertEquals("cust-123", record.key());
        assertEquals("new@example.com", record.value().getEmail());
    }
}
```

## Layer 2 — Integration test with Testcontainers (section 10.3.2, Figure 10.11)

A real (Dockerized) Kafka broker is started for the test lifecycle. The test
invokes the real `ProfileService`, which sends through the real producer
path, then a test consumer subscribes to the `profiles` topic and verifies
the message actually landed in Kafka.

```java
@Testcontainers
class ProfileServiceIntegrationTest {

    @Container
    static KafkaContainer kafka =
            new KafkaContainer(DockerImageName.parse("apache/kafka:latest"));

    private ProfileService profileService;
    private KafkaConsumer<String, ProfileUpdated> testConsumer;

    @BeforeEach
    void setUp() {
        profileService = new ProfileService(kafka.getBootstrapServers());

        var consumerProps = Map.of(
                ConsumerConfig.BOOTSTRAP_SERVERS_CONFIG, kafka.getBootstrapServers(),
                ConsumerConfig.GROUP_ID_CONFIG, "profile-test-consumer",
                ConsumerConfig.AUTO_OFFSET_RESET_CONFIG, "earliest"
        );
        testConsumer = new KafkaConsumer<>(consumerProps, new StringDeserializer(),
                new ProfileUpdatedDeserializer());
        testConsumer.subscribe(List.of("profiles"));
    }

    @Test
    void updateProfile_sendsMessageToRealBroker() {
        // Act — exercise the real producer code path
        profileService.updateProfile(new ProfileUpdateRequest("cust-123", "new@example.com"));

        // Assert — consume from the real (test) cluster and verify content
        ConsumerRecords<String, ProfileUpdated> records =
                testConsumer.poll(Duration.ofSeconds(10));

        assertEquals(1, records.count());
        ConsumerRecord<String, ProfileUpdated> record = records.iterator().next();
        assertEquals("cust-123", record.key());
        assertEquals("new@example.com", record.value().getEmail());
    }

    @AfterEach
    void tearDown() {
        testConsumer.close();
    }
}
```

shortcut: these snippets omit Schema Registry wiring and Avro
(de)serializer config for brevity — in a real ODS-style setup the value
(de)serializers would be Avro-based against the Schema Registry defined in
`Ch10-gitops-topic-config.yaml`, not a hand-rolled `ProfileUpdatedDeserializer`.
Upgrade to real Avro serde classes before using this as a template for
production test code.
