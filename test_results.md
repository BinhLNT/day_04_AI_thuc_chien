**Test case 1**: "Xin chào! Tôi đang muốn đi du lịch nhưng chưa biết đi đâu."

Bạn: Xin chào! Tôi đang muốn đi du lịch nhưng chưa biết đi đâu.

TravelBuddy đang suy nghĩ...

[LOG] Trả lời trực tiếp

TravelBuddy: Chào bạn! Rất vui được giúp bạn lên kế hoạch cho chuyến đi. Để mình tư vấn tốt nhất, bạn có thể cho mình biết một vài thông tin được không?

1.  Bạn muốn đi từ đâu?
2.  Bạn có điểm đến nào trong đầu chưa, hay muốn mình gợi ý?
3.  Ngân sách dự kiến cho chuyến đi của bạn là khoảng bao nhiêu?
   
**Test case 2**: "Tìm giúp tôi chuyến bay từ Hà Nội đi Đà Nẵng."

Bạn: Tìm giúp tôi chuyến bay từ Hà Nội đi Đà Nẵng 

TravelBuddy đang suy nghĩ...

[LOG] Gọi tool: search_flights({'origin': 'Hà Nội', 'destination': 'Đà Nẵng'})

[LOG] Trả lời trực tiếp

TravelBuddy: Tuyệt vời! Có một vài lựa chọn cho bạn đây:

*   **Vietnam Airlines:**
    *   Chuyến 06:00-07:20: 1.450.000đ (phổ thông)
    *   Chuyến 14:00-15:20: 2.800.000đ (thương gia)
*   **VietJet Air:**
    *   Chuyến 08:30-09:50: 890.000đ (phổ thông)
*   **Bamboo Airways:**
    *   Chuyến 11:00-12:20: 1.200.000đ (phổ thông)

Bạn muốn mình tìm khách sạn ở Đà Nẵng luôn không? Nếu có, bạn cho mình biết ngân sách tổng của chuyến đi là bao nhiêu nhé, để mình trừ tiền vé máy bay ra rồi tìm khách sạn phù hợp cho bạn!

**Test case 3**: "Tôi ở Hà Nội, muốn đi Phúc Quốc 2 đêm, budget 5 triệu. Tư vấn giúp!"

Bạn: Tôi ở Hà Nội, muốn đi Phúc Quốc 2 đêm, budget 5 triệu. Tư vấn giúp!

TravelBuddy đang suy nghĩ...

[LOG] Gọi tool: search_flights({'origin': 'Hà Nội', 'destination': 'Phú Quốc'})

[LOG] Gọi tool: search_hotels({'max_price_per_night': 1950000, 'city': 'Phú Quốc'})

[LOG] Gọi tool: calculate_budget({'total_budget': 5000000, 'expenses': '- Vé máy bay (VietJet Air): 1,100,000đ\n- Khách sạn (Lahana Resort, 2 đêm): 1,600,000đ'})

[LOG] Gọi tool: calculate_budget({'expenses': 'Vé máy bay:1100000,Khách sạn:1600000', 'total_budget': 5000000})

[LOG] Trả lời trực tiếp

TravelBuddy: Chào bạn, mình đã lên kế hoạch vi vu Phú Quốc cho bạn đây!

Chuyến bay:
*   **VietJet Air** (16:00-18:15): 1,100,000đ (vé một chiều, bạn nhớ đặt vé khứ hồi nhé!)

Khách sạn:
*   **Lahana Resort (3 sao)**: 800,000đ/đêm. Tổng 1,600,000đ cho 2 đêm.

Tổng chi phí ước tính:
Bảng chi phí:
- Vé máy bay: 1,100,000đ
- Khách sạn: 1,600,000đ
---
Tổng chi: 2,700,000đ
Ngân sách: 5,000,000đ
Còn lại: 2,300,000đ

Gợi ý thêm:
Với 2,300,000đ còn lại, bạn có thể thoải mái chi tiêu cho ăn uống, đi lại và tham quan các điểm du lịch nổi tiếng ở Phú Quốc như VinWonders, Grand World, Hòn Thơm, Bãi Sao, Dinh Cậu... Chúc bạn có một chuyến đi thật vui vẻ!

**Test case 4**: "Tôi muốn đặt khách sạn"

Bạn: Tôi muốn đặt khách sạn

TravelBuddy đang suy nghĩ...

[LOG] Trả lời trực tiếp

TravelBuddy: Bạn muốn đặt khách sạn ở thành phố nào? Dự kiến ở mấy đêm và ngân sách khoảng bao nhiêu?

**Test case 4**: "Giải giúp tôi bài tập lập trình Python về linked list"

Bạn: Giải giúp tôi bài tập lập trình Python về linked list

TravelBuddy đang suy nghĩ...

[LOG] Trả lời trực tiếp

TravelBuddy: Xin lỗi, mình là trợ lý du lịch của TravelBuddy nên chỉ có thể giúp bạn lên kế hoạch vi vu thôi. Về vấn đề lập trình Python, bạn tham khảo các nguồn khác nhé!