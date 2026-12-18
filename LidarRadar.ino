
void setup() {
  // put your setup code here, to run once:
  Serial.begin(115200);
  
}

void loop() {
  // put your main code here, to run repeatedly:
  for(int i = 0; i <= 180; i++){
    int distance = 200;
    if( i >= 60 && i <= 80){
      distance = 80;
    }
    Serial.print(i);
    Serial.print(", ");
    Serial.print(distance);
    Serial.print("\n");
    delay(20);
  } 
  
} 
