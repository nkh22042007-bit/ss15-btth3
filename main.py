# Biến toàn cục (Global variables)
available_seats = 50
flight_revenue = 0.0
BASE_PRICE = 2000.0

# ==========================================
# CÁC HÀM XỬ LÝ NGHIỆP VỤ (FUNCTIONS)
# ==========================================

def calculate_price(ticket_amount: int, ticket_class: int) -> tuple:
    """Tính toán tổng tiền và tiền tạm tính của vé dựa trên hạng ghế."""
    global BASE_PRICE
    price_per_ticket = BASE_PRICE if ticket_class == 1 else BASE_PRICE * 1.5
    
    sub_total_price = ticket_amount * price_per_ticket
    total_final = sub_total_price * 1.05  # Cộng 5% phí dịch vụ sần bay
    
    return total_final, sub_total_price


def process_ticket(ticket_amount: int, sub_total: float, total_final: float, ticket_class: int) -> bool:
    """Xử lý trừ ghế trống, cộng doanh thu và in hóa đơn đặt vé."""
    global available_seats, flight_revenue
    
    if ticket_amount > available_seats:
        print(f"-> LỖI: Không đủ ghế để bán! Hiện tại chỉ còn {available_seats} ghế trống.")
        return False  # Trả về False để báo hiệu thất bại
    
    # Cập nhật dữ liệu hệ thống
    available_seats -= ticket_amount
    flight_revenue += total_final
    
    # Hiển thị hóa đơn
    class_name = "Economy" if ticket_class == 1 else "Business"
    print("\n-> Xác nhận đặt chỗ:")
    print(f"Số lượng: {ticket_amount} | Hạng: {class_name}")
    print(f"Tạm tính: ${sub_total:,.1f}")
    print(f"Phí dịch vụ (5%): ${total_final - sub_total:,.1f}")
    print(f"Tổng thanh toán: ${total_final:,.1f}")
    print("Đặt vé thành công!")
    return True  # Trả về True khi hoàn tất giao dịch thành công


def cancel_ticket(cancel_quantity: int) -> bool:
    """Xử lý hủy vé, hoàn lại 80% tiền và cập nhật lại số ghế trống."""
    global BASE_PRICE, available_seats, flight_revenue
    
    # Tính toán số ghế thực tế đã được đặt trước đó
    booked_seats = 50 - available_seats
    
    # Chặn bẫy lỗi: Không thể hủy số lượng vé nhiều hơn số vé đang có trên hệ thống
    if cancel_quantity > booked_seats:
        print(f"-> LỖI: Số lượng vé muốn hủy vượt quá số lượng vé đã đặt thực tế ({booked_seats} vé).")
        return False
        
    refund_price_per_ticket = BASE_PRICE * 0.8
    total_refund = refund_price_per_ticket * cancel_quantity
    
    # Cập nhật lại hệ thống
    available_seats += cancel_quantity
    flight_revenue -= total_refund
    
    print(f">> Hủy vé thành công. Hệ thống đã hoàn lại: ${total_refund:,.2f} (80% giá cơ bản).")
    return True


def report_flight_status():
    """In ra báo cáo chi tiết về tình trạng chuyến bay hiện tại."""
    total_capacity = 50
    booked_seat = total_capacity - available_seats
    
    print(f"\n{' TÌNH TRẠNG CHUYẾN BAY VN2026 '.center(50, '=')}")
    print(f"Sức chứa tối đa: {total_capacity}")
    print(f"Ghế đã đặt     : {booked_seat}")
    print(f"Ghế trống      : {available_seats}")
    print(f"Tổng doanh thu : ${flight_revenue:,.2f}")
    print("=" * 50)

# ==========================================
# HÀM ĐIỀU HƯỚNG CHÍNH (MAIN MENU)
# ==========================================
def main():
    flight_info = {"flight_code": "VN2026", "departure": "Hà Nội"}

    while True:
        print("\n============= SKYBOOKING SYSTEM =============")
        print(f"Chuyến bay: {flight_info['flight_code']} | Khởi hành: {flight_info['departure']}")
        print("1. Đặt vé máy bay")
        print("2. Hủy vé & Hoàn tiền")
        print("3. Xem tình trạng chuyến bay")
        print("4. Đóng hệ thống")
        print("=============================================")
        
        try:
            choice = int(input("Chọn chức năng (1-4): "))

            if choice < 1 or choice > 4:
                print("-> LỖI: Lựa chọn không hợp lệ, vui lòng nhập từ 1-4!")
                continue

            match choice:
                case 1:
                    print("\n--- ĐẶT VÉ MÁY BAY ---")
                    while True:
                        try:
                            ticket_amount = int(input("Nhập số lượng vé muốn mua: "))
                            if ticket_amount <= 0:
                                print("-> LỖI: Số lượng vé phải lớn hơn 0!")
                                continue
                                
                            ticket_class = int(input("Nhập hạng vé (1: Economy, 2: Business): "))
                            if ticket_class not in [1, 2]:
                                print("-> LỖI: Chỉ được nhập vào 1 hoặc 2!")
                                continue
                            
                            # Tính toán chi phí
                            total_final, sub_total_price = calculate_price(ticket_amount, ticket_class)
                            
                            # Thực thi đặt vé và kiểm tra trạng thái trả về
                            if process_ticket(ticket_amount, sub_total_price, total_final, ticket_class):
                                break  # Chỉ thoát vòng lặp nhập liệu khi ĐẶT THÀNH CÔNG
                                
                        except ValueError:
                            print("-> LỖI: Dữ liệu không hợp lệ! Vui lòng nhập số.")
                
                case 2:
                    print("\n--- HỦY VÉ & HOÀN TIỀN ---")
                    while True:
                        try:
                            cancel_quantity = int(input("Nhập số lượng vé muốn hủy: "))
                            if cancel_quantity <= 0:
                                print("-> LỖI: Số lượng hủy phải lớn hơn 0!")
                                continue
                            
                            # Thực thi hủy vé và check trạng thái
                            if cancel_ticket(cancel_quantity):
                                break  # Chỉ thoát khi HỦY THÀNH CÔNG
                                
                        except ValueError:
                            print("-> LỖI: Dữ liệu không hợp lệ! Vui lòng nhập số.")
                            
                case 3:
                    report_flight_status()
                    
                case 4:
                    print("\n>> Đóng hệ thống thành công. Tạm biệt!")
                    break

        except ValueError:
            print("-> LỖI: Vui lòng nhập số nguyên từ 1 đến 4!")

if __name__ == "__main__":
    main()