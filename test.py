players_list=[
    {
        "player_id":"CT001",
        "Name":"Nguyễn văn A",
        "Matches":10,
        "goals":70,
        "support":65,
        "avg":368,
        "avg_title":"Ngôi sao đẳng cấp"

    }

]
def percent(Matches,goals,support):
        percent = (Matches*1)+(goals*3)+(support*2)
        
        return percent  

def ranking(Matches,goals,support):
    percent = (Matches*1)+(goals*3)+(support*2)
    if percent <15:
        rank = "Cần thanh lý / Cho mượn"
    elif percent >= 15 and percent < 30:
        rank = "Dự bị chiến lược"
    elif percent >= 30 and percent < 50:
        rank = "Trụ cột đội bóng"
    else :
        rank="Ngôi sao đẳng cấp"
    
    return rank

            
def display_list():
    if len(players_list)==0:
        print(" Danh sách cầu thủ rỗng")
    else:
        print("Danh sách cầu thủ")
        print(f"{'ID':<10}|{'Tên':<20}|{'Số trận':<20}|{'Số bàn':<10}|{'Kiến tạo':<10}|{'Hiệu suất':<10}|{'Phong độ':<15}|")
        for player in players_list:
            print(f"{player['player_id']:<10}|{player['Name']:<20}|{player['Matches']:<20}|{player['goals']:<10}|{player['support']:<10}|{player['avg']:<10}|{player['avg_title']:<15}|")
            

def add_player(players):
    player={}
    while True:
        player["player_id"]=input("Nhập id cầu thủ:").strip().upper()
        found=False
        if not player["player_id"]:
            print("Id cầu thù không đc để trống")
            continue

        for p in players_list:
            if p["player_id"]==player["player_id"]:
                found=True
                break

        if found:
            print("Id cầu thủ đã tồn tại trong danh sách vui lòng nhập lại")
            continue
        else:
            break

    while True:
        player["Name"]=input("Nhập tên cầu thủ:").strip()
        
        if not player["Name"]:
            print("Tên cầu thù không đc để trống")
            continue
        else:
            break

    while True:
        try:
            player["Matches"]=int(input("Nhập số trận đã chơi:"))
            if  player["Matches"] < 0 or player["Matches"] >  50:
                continue
            else:
                break          


        except ValueError:
            print("Vui lòng nhập đúng định dạng:")

    while True:
        try:
            player["goals"]=int(input("Nhập số bàn đã ghi:"))
            if  player["goals"] < 0 or  player["goals"] >  1000:
                print("Vui lòng nhập số bàn thắng hợp lệ")
                continue
            else:
                break          


        except ValueError:
            print("Vui lòng nhập đúng định dạng")


    while True:
        try:
            player["support"]=int(input("Nhập số kiến tạo:"))
            if  player["support"] < 0 or player["support"] >  1000:
                print("Vui lòng nhập số kiến tạo hợp lệ")
                continue
            else:
                break          


        except ValueError:
            print("Vui lòng nhập đúng định dạng")


    player["avg"]=percent(player["Matches"],player["goals"],player["support"])
    player["avg_title"]=ranking(player["Matches"],player["goals"],player["support"])
    players_list.append(player)
    print("Thêm cầu thủ thành công")
    
    print(f"Phong độ cầu thủ :{ranking(player["Matches"],player["goals"],player["support"])}")
def update_player(players):
    while True:
        player_id=input("Nhập id cầu thủ:").strip().upper()
        found=False
        if not player_id:
            print("Id cầu thù không đc để trống")
            continue

        for p in players_list:
            if p["player_id"]==player_id:
                p["Matches"]+=1
                while True:
                    try:
                        p["goals"]+=int(input("Nhập số bàn đã ghi:"))
                        if  p["goals"] < 0 or  p["goals"] >  1000:
                            print("Vui lòng nhập số bàn thắng hợp lệ")
                            continue
                        else:
                            break          
                    except ValueError:
                        print("Vui lòng nhập đúng định dạng")

                while True:
                    try:
                        p["support"]+=int(input("Nhập số kiến tạo đã ghi:"))
                        if  p["support"] < 0 or  p["support"] >  1000:
                            print("Vui lòng nhập số bàn thắng hợp lệ")
                            continue
                        else:
                            break          
                    except ValueError:
                        print("Vui lòng nhập đúng định dạng")
                
                p["avg"] = percent(p["Matches"], p["goals"], p["support"])
                p["avg_title"] = ranking(p["Matches"], p["goals"], p["support"])
                print(f'Phong độ cầu thủ:{ranking(p["Matches"],p["goals"],p["support"])}')
                
                
                found=True
                break
            
        
        if not found:
            print("Không tìm thấy cầu thủ cần cập nhật")
            break
        else: 
            break
       

def delete_player(players):
    while True:
        player_id=input("Nhập id cầu thủ:").strip().upper()
        found=False
        if not player_id:
            print("Id cầu thù không đc để trống")
            continue

        for p in players_list:
            if p["player_id"]==player_id:
                found=True
                choice=input("Xác nhận xóa (Y/N)").upper()
                if choice=="Y":
                    players_list.remove(p)
                    print(f"Đã xóa thành công cầu thủ:{player_id}")
                elif choice=="N":
                    break
                
                break

        if not found:
            print("kHÔNG tìm thấy id cầu thủ cần xóa")
            break
        else:
            break

  



def find_player(players):
    
    choice=int(input("""
1:Tìm kiếm theo id
2:Tìm kiếm theo tên  
"""))
    match choice:
        case 1:
            player_id=input("Nhập mã sinh viên cần tìm kiếm:").strip().upper()
            found=False
            for p in players_list:
                if p["player_id"]==player_id:
                    found=True
                    print("Tìm kiếm thành công!")
                    print(f"{'ID':<10}|{'Tên':<20}|{'Số trận':<20}|{'Số bàn':<10}|{'Kiến tạo':<10}|{'Hiệu suất':<10}|{'Phong độ':<10}|")
                    print(f"{p['player_id']:<10}|{p['Name']:<20}|{p['Matches']:<20}|{p['goals']:<10}|{p['support']:<10}|{p['avg']:<10}|{p['avg_title']:<10}|")
                    break
            
            if not found:
                print("Không tìm thấy cầu thủ")
                
        case 2:  
            while True:
                keyword = input("Nhập từ khóa tên bệnh nhân : ").strip().upper()
                if keyword =="":
                    print("Từ khóa tìm kiếm không được để trống!")
                    continue
                break
            results = list(filter(
                lambda player: keyword in player["Name"].upper(),players_list
            ))

            if len(results) == 0:
                print("Không tìm thấy cầu thủ nào có tên như v.")
            
         
            print("Kết quả tìm kiếm:")
            for i, player in enumerate(results, start=1):
                print(f"{i}. Mã: {player['player_id']} | Tên: {player['Name']} | Số trận: {player['Matches']} | Số bàn: {player['goals']} | Kiến tạo: {player['support']} | Hiệu suất: {player['avg']:.2f} | Phong độ: {player['avg_title']}")

                print(f"\nCó tổng cộng {len(results)} có tên chứa '{keyword}'.")

def commnet_about_player(players):
    best=0
    good=0
    bad=0
    worst=0

    for p in players_list:
        if p["avg_title"]=="Ngôi sao đẳng cấp":
            best+=1
        elif p["avg_title"]=="Trụ cột đội bóng":
            good+=1
        elif p["avg_title"]=="Dự bị chiến lực":
            bad+=1
        elif p["avg_title"]== "Cần thanh lý / Cho mượn":
            worst+=1
    print(f"Ngôi sao đẳng cấp:{best} người |Trụ cột đội bóng:{good} người|Dự bị chiến lực:{bad} người|Cần thanh lý / Cho mượn:{worst} người")

if __name__ == "__main__":
    while True:
        print("===== HỆ THỐNG QUẢN LÝ CẦU THỦ =====")
        print("1. Hiển thị danh sách cầu thủ")
        print("2. Tiếp nhận cầu thủ mới")
        print("3. Cập nhật thông tin cầu thủ")
        print("4. Xóa cầu thủ")
        print("5. Tìm kiếm cầu thủ theo mã hoặc tên")
        print("6. Thống kê điểm TB")
        print("7. Thoát chương trình")
        print("===================================================")
        choice = int(input("Lựa chọn của bạn: "))
        match choice:
            case 1:
                display_list()
            case 2:
                add_player(players_list)
            case 3:
                update_player(players_list)
            case 4:
                delete_player(players_list)
            case 5:
                find_player(players_list)
            case 6:
                commnet_about_player(players_list)
            case 7:
                print("Thoát chương trình")
                break
        