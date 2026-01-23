/**
 * ESP32 Servo Switch Pusher - WiFi & Bluetooth Control
 *
 * 이 코드는 ESP32를 사용하여 SG90 서보 모터를 제어하고
 * WiFi 또는 블루투스를 통해 원격으로 벽 스위치를 누르는 예제입니다.
 *
 * 필요한 라이브러리:
 * - ESP32Servo (by Kevin Harrington)
 *
 * 설치 방법:
 * Arduino IDE -> 도구 -> 라이브러리 관리 -> "ESP32Servo" 검색 및 설치
 *
 * 작성일: 2026-01-23
 */

#include <WiFi.h>
#include <WebServer.h>
#include <ESP32Servo.h>

// ============================================================================
// 설정 - 여기를 수정하세요
// ============================================================================

// WiFi 설정
const char* ssid = "YOUR_WIFI_SSID";      // WiFi 이름
const char* password = "YOUR_WIFI_PASSWORD"; // WiFi 비밀번호

// 서보 설정
const int SERVO_PIN = 18;           // 서보 신호 핀 (GPIO 18)
const int SERVO_REST_ANGLE = 0;     // 대기 위치 (스위치에서 떨어진 상태)
const int SERVO_PUSH_ANGLE = 90;    // 누르기 위치 (스위치 누름)
const int PUSH_DURATION = 500;      // 누르는 시간 (밀리초)

// LED 설정 (ESP32 내장 LED)
const int LED_PIN = 2;

// ============================================================================
// 전역 변수
// ============================================================================

Servo myServo;
WebServer server(80);
bool servoAttached = false;

// ============================================================================
// 서보 제어 함수
// ============================================================================

/**
 * 서보를 초기 위치로 이동
 */
void servoRest() {
  if (!servoAttached) {
    myServo.attach(SERVO_PIN);
    servoAttached = true;
  }
  myServo.write(SERVO_REST_ANGLE);
  Serial.println("서보: 대기 위치");
}

/**
 * 스위치를 1회 누르기 (클릭)
 */
void pressSwitch() {
  Serial.println("스위치 누르기 시작...");

  // LED 켜기 (동작 표시)
  digitalWrite(LED_PIN, HIGH);

  // 서보 부착 (전력 절약을 위해 필요할 때만 부착)
  if (!servoAttached) {
    myServo.attach(SERVO_PIN);
    servoAttached = true;
  }

  // 스위치 누르기
  myServo.write(SERVO_PUSH_ANGLE);
  Serial.println("서보: 누르기 위치");

  // 지정된 시간동안 누르고 있기
  delay(PUSH_DURATION);

  // 원래 위치로 복귀
  myServo.write(SERVO_REST_ANGLE);
  Serial.println("서보: 대기 위치로 복귀");

  // LED 끄기
  digitalWrite(LED_PIN, LOW);

  // 약간의 대기 후 서보 분리 (전력 절약 및 떨림 방지)
  delay(500);
  myServo.detach();
  servoAttached = false;

  Serial.println("스위치 누르기 완료");
}

// ============================================================================
// 웹서버 핸들러
// ============================================================================

/**
 * 루트 페이지 - 제어 UI
 */
void handleRoot() {
  String html = "<!DOCTYPE html><html><head>";
  html += "<meta charset='UTF-8'>";
  html += "<meta name='viewport' content='width=device-width, initial-scale=1'>";
  html += "<title>ESP32 스위치 컨트롤</title>";
  html += "<style>";
  html += "body { font-family: Arial, sans-serif; text-align: center; margin: 50px; background: #f0f0f0; }";
  html += ".container { max-width: 400px; margin: 0 auto; background: white; padding: 30px; border-radius: 10px; box-shadow: 0 4px 6px rgba(0,0,0,0.1); }";
  html += "h1 { color: #333; }";
  html += "button { background: #4CAF50; color: white; border: none; padding: 20px 40px; font-size: 24px; border-radius: 10px; cursor: pointer; width: 100%; margin: 10px 0; }";
  html += "button:hover { background: #45a049; }";
  html += "button:active { background: #3d8b40; transform: scale(0.98); }";
  html += ".status { margin: 20px 0; padding: 15px; background: #e8f5e9; border-radius: 5px; }";
  html += ".info { font-size: 12px; color: #666; margin-top: 20px; }";
  html += "</style>";
  html += "</head><body>";
  html += "<div class='container'>";
  html += "<h1>🔌 ESP32 스위치</h1>";
  html += "<div class='status'>대기 중...</div>";
  html += "<button onclick='pressButton()'>스위치 누르기</button>";
  html += "<div class='info'>";
  html += "IP: " + WiFi.localIP().toString() + "<br>";
  html += "신호강도: " + String(WiFi.RSSI()) + " dBm";
  html += "</div>";
  html += "</div>";
  html += "<script>";
  html += "function pressButton() {";
  html += "  document.querySelector('.status').textContent = '누르는 중...';";
  html += "  fetch('/press').then(response => response.text()).then(data => {";
  html += "    document.querySelector('.status').textContent = data;";
  html += "    setTimeout(() => { document.querySelector('.status').textContent = '대기 중...'; }, 2000);";
  html += "  }).catch(error => {";
  html += "    document.querySelector('.status').textContent = '오류 발생';";
  html += "  });";
  html += "}";
  html += "</script>";
  html += "</body></html>";

  server.send(200, "text/html", html);
}

/**
 * 스위치 누르기 API
 */
void handlePress() {
  pressSwitch();
  server.send(200, "text/plain", "스위치를 눌렀습니다!");
}

/**
 * 서보 테스트 - 각도를 URL로 받아서 이동
 * 사용법: http://[ESP32_IP]/test?angle=45
 */
void handleTest() {
  if (server.hasArg("angle")) {
    int angle = server.arg("angle").toInt();
    if (angle >= 0 && angle <= 180) {
      if (!servoAttached) {
        myServo.attach(SERVO_PIN);
        servoAttached = true;
      }
      myServo.write(angle);
      server.send(200, "text/plain", "서보를 " + String(angle) + "도로 이동했습니다.");
      Serial.println("테스트: 서보 " + String(angle) + "도 이동");
    } else {
      server.send(400, "text/plain", "각도는 0-180 사이여야 합니다.");
    }
  } else {
    server.send(400, "text/plain", "angle 파라미터가 필요합니다.");
  }
}

/**
 * 상태 확인 API
 */
void handleStatus() {
  String json = "{";
  json += "\"wifi_connected\":" + String(WiFi.status() == WL_CONNECTED ? "true" : "false") + ",";
  json += "\"ip\":\"" + WiFi.localIP().toString() + "\",";
  json += "\"rssi\":" + String(WiFi.RSSI()) + ",";
  json += "\"servo_attached\":" + String(servoAttached ? "true" : "false");
  json += "}";
  server.send(200, "application/json", json);
}

/**
 * 404 에러 처리
 */
void handleNotFound() {
  server.send(404, "text/plain", "404: Not Found");
}

// ============================================================================
// 셋업
// ============================================================================

void setup() {
  // 시리얼 통신 초기화
  Serial.begin(115200);
  Serial.println("\n\n===================================");
  Serial.println("ESP32 서보 스위치 컨트롤러");
  Serial.println("===================================\n");

  // LED 핀 설정
  pinMode(LED_PIN, OUTPUT);
  digitalWrite(LED_PIN, LOW);

  // 서보 초기화
  ESP32PWM::allocateTimer(0);
  ESP32PWM::allocateTimer(1);
  ESP32PWM::allocateTimer(2);
  ESP32PWM::allocateTimer(3);
  myServo.setPeriodHertz(50);    // 표준 서보 주파수 50Hz

  // 서보를 대기 위치로
  servoRest();
  delay(1000);
  myServo.detach();
  servoAttached = false;

  // WiFi 연결
  Serial.print("WiFi 연결 중: ");
  Serial.println(ssid);

  WiFi.mode(WIFI_STA);
  WiFi.begin(ssid, password);

  // WiFi 연결 대기 (최대 20초)
  int attempts = 0;
  while (WiFi.status() != WL_CONNECTED && attempts < 40) {
    delay(500);
    Serial.print(".");
    digitalWrite(LED_PIN, !digitalRead(LED_PIN)); // LED 깜빡임
    attempts++;
  }

  digitalWrite(LED_PIN, LOW);

  if (WiFi.status() == WL_CONNECTED) {
    Serial.println("\n\nWiFi 연결 성공!");
    Serial.print("IP 주소: ");
    Serial.println(WiFi.localIP());
    Serial.print("신호 강도: ");
    Serial.print(WiFi.RSSI());
    Serial.println(" dBm");

    // 웹서버 라우트 설정
    server.on("/", handleRoot);
    server.on("/press", handlePress);
    server.on("/test", handleTest);
    server.on("/status", handleStatus);
    server.onNotFound(handleNotFound);

    // 웹서버 시작
    server.begin();
    Serial.println("\n웹서버 시작!");
    Serial.println("브라우저에서 접속: http://" + WiFi.localIP().toString());
    Serial.println("\nAPI 엔드포인트:");
    Serial.println("  GET /         - 제어 UI");
    Serial.println("  GET /press    - 스위치 누르기");
    Serial.println("  GET /test?angle=N - 서보 각도 테스트");
    Serial.println("  GET /status   - 상태 확인");
  } else {
    Serial.println("\n\nWiFi 연결 실패!");
    Serial.println("SSID와 비밀번호를 확인하세요.");
  }

  Serial.println("\n===================================\n");
}

// ============================================================================
// 메인 루프
// ============================================================================

void loop() {
  // 웹서버 요청 처리
  server.handleClient();

  // 여기에 추가 기능을 구현할 수 있습니다
  // 예: 블루투스 제어, 타이머 기반 자동 제어 등
}

// ============================================================================
// 추가 기능 아이디어 (주석 처리됨)
// ============================================================================

/*
// 블루투스 시리얼 제어 예제
#include <BluetoothSerial.h>

BluetoothSerial SerialBT;

void setupBluetooth() {
  SerialBT.begin("ESP32_Switch"); // 블루투스 장치 이름
  Serial.println("블루투스 시작: ESP32_Switch");
}

void loopBluetooth() {
  if (SerialBT.available()) {
    char cmd = SerialBT.read();
    if (cmd == 'P' || cmd == 'p') {
      pressSwitch();
      SerialBT.println("스위치를 눌렀습니다!");
    }
  }
}
*/

/*
// 스케줄 기반 자동 제어 예제
#include <time.h>

void setupTime() {
  configTime(9 * 3600, 0, "pool.ntp.org"); // GMT+9 (한국 시간)
}

void checkSchedule() {
  struct tm timeinfo;
  if (getLocalTime(&timeinfo)) {
    // 매일 오전 7시에 스위치 켜기
    if (timeinfo.tm_hour == 7 && timeinfo.tm_min == 0 && timeinfo.tm_sec == 0) {
      pressSwitch();
    }
    // 매일 오후 11시에 스위치 끄기
    if (timeinfo.tm_hour == 23 && timeinfo.tm_min == 0 && timeinfo.tm_sec == 0) {
      pressSwitch();
    }
  }
}
*/
