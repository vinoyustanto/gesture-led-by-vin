#define LED1 27
#define LED2 26
#define LED3 25
#define LED4 33

void setup() {
  Serial.begin(9600);
  pinMode(LED1, OUTPUT);
  pinMode(LED2, OUTPUT);
  pinMode(LED3, OUTPUT);
  pinMode(LED4, OUTPUT);
}

void loop() {
  if (Serial.available()) {
    String cmd = Serial.readStringUntil('\n');
    cmd.trim();

    if (cmd == "L1_ON") digitalWrite(LED1, HIGH);
    else if (cmd == "L1_OFF") digitalWrite(LED1, LOW);

    else if (cmd == "L2_ON") digitalWrite(LED2, HIGH);
    else if (cmd == "L2_OFF") digitalWrite(LED2, LOW);

    else if (cmd == "L3_ON") digitalWrite(LED3, HIGH);
    else if (cmd == "L3_OFF") digitalWrite(LED3, LOW);

    else if (cmd == "L4_ON") digitalWrite(LED4, HIGH);
    else if (cmd == "L4_OFF") digitalWrite(LED4, LOW);
  }
}
