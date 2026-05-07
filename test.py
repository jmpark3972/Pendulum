import serial
import time

SERIAL_PORT = "/dev/ttyUSB0"
BAUD_RATE = 1000000

def send_servo_command(id, addr, value):
    length = 7
    instruction = 0x03

    val_l = value & 0xFF
    val_h = (value >> 8) & 0xFF

    packet = [0xFF, 0xFF, id, length, instruction, addr, val_l, val_h]

    # 체크섬 계산: ~(ID + Length + Instruction + Addr + DataL + DataH) & 0xFF
    checksum = ~(sum(packet[2:]) & 0xFF) & 0xFF
    packet.append(checksum)

    with serial.Serial(SERIAL_PORT, BAUD_RATE, timeout=1) as ser:
        ser.write(bytearray(packet))

def move_servo(id, position, speed):
# 속도 설정 (주소 0x2E)
    send_servo_command(id, 0x2E, speed)
    # 위치 설정 (주소 0x2A, 범위 0-4095)
    send_servo_command(id, 0x2A, position)

try:
    print("테스트를 시작한다.")
    servo_id = 1

    # 1. 중앙으로 이동 (2048)
    print("중앙 위치로 이동한다.")
    move_servo(servo_id, 2048, 500)
    time.sleep(2)

    # 2. 오른쪽으로 이동 (3000)
    print("오른쪽으로 이동한다.")
    move_servo(servo_id, 3000, 500)
    time.sleep(1)

    # 3. 왼쪽으로 이동 (1000)
    print("왼쪽으로 이동한다.")
    move_servo(servo_id, 1000, 500)
    time.sleep(1)

    # 4. 다시 중앙으로 복귀
    print("테스트 종료 후 복귀한다.")
    move_servo(servo_id, 2048, 500)
except Exception as error:
    print(f"오류가 발생했다: {error}")