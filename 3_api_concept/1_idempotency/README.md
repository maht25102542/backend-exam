## Question
![](/assets/q_idempotency.png)
## Response Section

Idempotency คือคุณสมบัติของ API ที่เมื่อมีการส่ง Request เดิมซ้ำหลายครั้ง ผลลัพธ์สุดท้ายที่เกิดขึ้นกับข้อมูลจะเหมือนกับการส่งเพียงครั้งเดียว

แนวคิดนี้มีความสำคัญในระบบที่อาจเกิดการส่ง Request ซ้ำจากปัญหาเครือข่าย การ Retry อัตโนมัติ หรือการกดปุ่มซ้ำของผู้ใช้งาน โดยช่วยป้องกันไม่ให้เกิดการสร้างหรือแก้ไขข้อมูลซ้ำโดยไม่ตั้งใจ

ตัวอย่าง HTTP Methods

- GET เป็น Idempotent เพราะการเรียกข้อมูลซ้ำหลายครั้งไม่ทำให้ข้อมูลเปลี่ยนแปลง
- PUT เป็น Idempotent เพราะการอัปเดตข้อมูลด้วยค่าเดิมซ้ำหลายครั้งจะได้ผลลัพธ์เหมือนเดิม
- DELETE เป็น Idempotent เพราะเมื่อลบข้อมูลสำเร็จแล้ว การเรียกซ้ำจะยังคงอยู่ในสถานะที่ข้อมูลถูกลบ
- POST โดยทั่วไปไม่เป็น Idempotent เพราะการเรียกซ้ำอาจสร้างข้อมูลใหม่หลายรายการ

ตัวอย่างการ Implement Idempotency ด้วย Python

สมมติว่าระบบรับคำสั่งสร้างรายการสั่งซื้อ โดยใช้ Idempotency Key เพื่อป้องกันการสร้างข้อมูลซ้ำ

```python
processed_requests = {}

def create_order(idempotency_key, order_data):
    if idempotency_key in processed_requests:
        return processed_requests[idempotency_key]

    result = {
        "order_id": 1001,
        "status": "created"
    }

    processed_requests[idempotency_key] = result
    return result


response1 = create_order(
    "abc123",
    {"product": "Laptop"}
)

response2 = create_order(
    "abc123",
    {"product": "Laptop"}
)

print(response1)
print(response2)

# {'order_id': 1001, 'status': 'created'}
# {'order_id': 1001, 'status': 'created'}