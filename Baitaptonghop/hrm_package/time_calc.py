from datetime import datetime


def evaluate_flex_time(attendance_book):
    print("\n--- ĐÁNH GIÁ FLEX-TIME ---")

    for employee in attendance_book:
        clock_in, clock_out = employee["times"]

        if clock_out is None:
            print(
                f"{employee['id']} - "
                f"Chưa chấm công ra."
            )
            continue

        in_time = datetime.strptime(
            clock_in,
            "%H:%M"
        )

        out_time = datetime.strptime(
            clock_out,
            "%H:%M"
        )

        if in_time > datetime.strptime(
            "10:00",
            "%H:%M"
        ):
            print(
                f"{employee['id']} - "
                f"Vi phạm: Đến muộn quá "
                f"90 phút."
            )

        else:
            working_time = out_time - in_time

            if working_time.total_seconds() < 9 * 3600:
                print(
                    f"{employee['id']} - "
                    f"Vi phạm: Về sớm, "
                    f"chưa hoàn thành đủ "
                    f"9 tiếng bù giờ."
                )
            else:
                print(
                    f"{employee['id']} - "
                    f"Hợp lệ: Hoàn thành "
                    f"ca làm việc."
                )
                