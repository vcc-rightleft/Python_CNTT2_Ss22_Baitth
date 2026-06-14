from datetime import datetime

def evaluate_flex_time(attendance_book):
    print("\n--- KẾT QUẢ ĐÁNH GIÁ VI PHẠM ---")
    
    limit_time = datetime.strptime("10:00", "%H:%M")
    
    for emp in attendance_book:
        clock_in_str, clock_out_str = emp["times"]
        
        if clock_in_str and clock_out_str:
            time_in = datetime.strptime(clock_in_str, "%H:%M")
            time_out = datetime.strptime(clock_out_str, "%H:%M")
            
            if time_in > limit_time:
                print(f" {emp['id']} - Vi phạm: Đến muộn quá 90 phút.")
            else:
                duration = time_out - time_in
                total_hours = duration.total_seconds() / 3600
                
                if total_hours < 9:
                    print(f" {emp['id']} - Vi phạm: Về sớm, chưa hoàn thành đủ 9 tiếng bù giờ.")
                else:
                    print(f" {emp['id']} - Hợp lệ: Hoàn thành ca làm việc.")