# 

import itertools

teams_list = []
match_schedule = []

def input_teams():
    global teams_list
    print("--- NHẬP DANH SÁCH ---")
    raw_input = input("Nhập các đội (cách nhau bởi dấu phẩy): ")
    
    if not raw_input.strip():
        print("Lỗi: Danh sách nhập vào không được để trống!")
        return

    processed_teams = [team.strip().upper() for team in raw_input.split(',')]
    processed_teams = [team for team in processed_teams if team]
    
    unique_teams = list(dict.fromkeys(processed_teams))
    
    teams_list = unique_teams
    print(f"Đã ghi nhận {len(teams_list)} đội: {teams_list}")


def create_schedule():
    global match_schedule
    print("\n--- LỊCH THI ĐẤU VÒNG BẢNG ---")
    
    if len(teams_list) < 2:
        print("Lỗi: Cần tối thiểu 2 đội để tạo lịch thi đấu.")
        match_schedule = []
        return

    combinations_object = itertools.combinations(teams_list, 2)

    match_schedule = [f"{team1} vs {team2}" for team1, team2 in combinations_object]

    for idx, match in enumerate(match_schedule, 1):
        print(f"{idx}. {match}")
        
    print(f"Tổng số trận đấu: {len(match_schedule)} trận.")


def generate_match_ids():
    print("--- MÃ TRẬN ĐẤU (MATCH ID) ---")
    
    if not match_schedule:
        print("Vui lòng tạo lịch thi đấu trước khi sinh mã ID.")

    for idx, match in enumerate(match_schedule, 1):
        team1, team2 = match.split(' vs ')

        code_team1 = f"{team1[:3]:X<3}"
        code_team2 = f"{team2[:3]:X<3}"

        match_id = f"M{idx:02d}-{code_team1}-{code_team2}"
        
        print(f"Trận {idx} ({match}) -> ID: {match_id}")


while True:
    print("\n================== ESPORTS MATCHMAKER ==================")
    print("1. Nhập danh sách Đội tuyển")
    print("2. Tạo lịch thi đấu (Combinations)")
    print("3. Tạo mã trận đấu tự động (F-String & Cắt chuỗi)")
    print("4. Đóng hệ thống")
    print("========================================================")
    
    choice = input("Chọn chức năng (1-4): ").strip()
    
    if choice == '1':
        input_teams()
    elif choice == '2':
        create_schedule()
    elif choice == '3':
        generate_match_ids()
    elif choice == '4':
        print("Đang đóng hệ thống... Tạm biệt!")
        break
    else:
        print("Lựa chọn không hợp lệ! Vui lòng chọn lại từ 1 đến 4.")