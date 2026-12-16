// Historical transcription of thesis Appendix 1 (May 2025).
// Recovered December 2026; missing closing loop brace inferred.
// Not validated for hardware use. Integer division and output bounds
// are retained from the appendix rather than silently corrected.
#define pwm_input A0
#define pwm_output 10
int pwmcount = 0;

void setup() {
    Serial.begin(115200);
    pinMode(pwm_input, INPUT);
    pinMode(pwm_output, OUTPUT);
    analogWrite(pwm_output, 0);
}

void loop() {
    if (analogRead(pwm_input) > 500) {
        pwmcount = pwmcount + 1;
    } else {
        analogWrite(pwm_output, (pwmcount / 10) * 255);
        Serial.print("PWM successful: ");
        Serial.println((pwmcount / 10) * 255);
        pwmcount = 0;
    }
}
