while True : 
    choice = (input("""_____HỆ THỐNG QUẢN LÍ NÔI DUNG TIK TOK ______
                   1.Nhập và phân tích thông tin video 
                   2.Chuẩn hóa tài khoản 
                   3. Kiểm tra tính hợp lệ của hashtag 
                   4. Tìm kiếm và thay thế từ khóa trong mô tả 
                   5.Thoát chương trình 
                   Nhập vào lựa chon của bạn (1-5): """))
    if int(choice) >=1 and int(choice) <=5 :
        match int(choice) :
            case 1 :
                while True:
                    name_account = input("Nhập vào tên tài khoản : ")
                    if name_account == "":
                        print("Tên tài khoản không được rỗng : ")
                    else :
                        break 
                title_video = input("Nhập vào tiêu đề video : ")
                while True:
                    descp_video = input("Nhập mô tả video : ")
                    if descp_video == "":
                        print("Mô tả video không được rỗng ")
                    else :
                        break
                hashtag = input("Nhập vào hashtag (Nếu có nhiều vui lòng nhập dấu phẩy khi nhập xong 1 hashtag): ")    

                print(f"""Tên tài khoản {name_account.strip()}
                        Tiêu đề video : {title_video.strip().title()}
                        Mô tả video : {descp_video.strip()} 
                        Số lượng từ mô tả video :{len(descp_video.strip().split(" "))}
                        Số lượng hashtag {len(hashtag.strip().split(","))}
                        Mô tả video được chuyển sang chữ hoa {descp_video.strip().upper()}
                        Mô tả video được chuyển sang chữ hoa {descp_video.strip().lower()}""")
            case 2:
                if name_account == "":
                    print("Vui lòng nhập tên trước khi chuẩn hóa ")
                    continue
                else:
                    name_account_after = "@" + name_account.strip().lower()
                    print(f"""Tên tài khoản ban đầu {name_account}
                        Tền tài khoản sau khi được chuẩn hóa : {name_account_after}""")
            case 3:
                    record_hashtag = hashtag.strip().split()
                    for i in range (1,len(record_hashtag)+1):
                        if record_hashtag[i] =="" :
                            print("hashtag không rỗng  ")
                        elif " " not in record_hashtag[i] :
                            print("hashtag không được có dấu cách : ")
                        elif not record_hashtag[i].startswith("#"):
                            print("hashtag phải bắt đầu bằng dấu #")
                        elif len(record_hashtag[i]) < 2:
                            print("hashtag phải có ít nhất 2 kí tự trở lên tính cả kí tự #")
                        elif not record_hashtag[i].startswith("#") and all(record_hashtag.isalnum() or ch == "_" for ch in record_hashtag[i][1:]):
                            print("hashtag phải là số hoặc chữ sau kí tự # ")
                        else:
                            print("hashtag hợp lệ ")
            case 4 : 
                find_word_descp = input("Nhập vào từ khóa cần tìm trong mô tả : ")
                replace_word = input("Nhập vào từ thay thế")

                check = descp_video.find(f"{find_word_descp}")

                if check != -1 :
                    print(descp_video.replace(find_word_descp,replace_word))
                else :
                    print("Không tìm thấy chữ từ cần tìm")
            case 5:
                print("Thoát chương trình ")
                break 
    else : 
        print("Vui lòng nhập số hợp lệ ")
        continue