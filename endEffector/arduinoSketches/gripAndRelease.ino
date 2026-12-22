const int PUMP = 3, VALVE = 4; // digital ports on arduino

void setup() {
  pinMode(PUMP, OUTPUT); 
  pinMode(VALVE, OUTPUT);
  pinMode(LED_BUILTIN, OUTPUT); 
  Serial.begin(115200); // choose baud rate
}

void loop() {

  if (Serial.available()) {
    char c = Serial.read();
    if (c == 'i') {
      Serial.println("Dylan's Arduino");
    }
    if (c == 'g') { 
      digitalWrite(VALVE, LOW); 
      digitalWrite(PUMP, HIGH); 
      Serial.println("OK grip"); 
      }
    if (c == 'r') { 
      digitalWrite(VALVE, HIGH);  
      digitalWrite(PUMP, LOW);  
      Serial.println("OK release"); 
      }
  }

}
