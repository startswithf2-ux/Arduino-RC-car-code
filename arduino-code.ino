const int pin9 = 9;
const int pin10 = 10;

void setup() {
  Serial.begin(9600);
  pinMode(pin9, OUTPUT);
  pinMode(pin10, OUTPUT);
  
  digitalWrite(pin9, LOW);   // Normal: starts LOW
  digitalWrite(pin10, HIGH); // Inverted: starts HIGH
}

void loop() {
  if (Serial.available() > 0) {
    char command = Serial.read();

    if (command == 'A') {
      digitalWrite(pin10, LOW);  // Pin 10 LOW while 'A' is held
    } 
    else if (command == 'a') {
      digitalWrite(pin10, HIGH); // Pin 10 returns to HIGH on release
    } 
    else if (command == 'D') {
      digitalWrite(pin9, HIGH);  // Pin 9 HIGH while 'D' is held
    } 
    else if (command == 'd') {
      digitalWrite(pin9, LOW);   // Pin 9 returns to LOW on release
    }
  }
}
