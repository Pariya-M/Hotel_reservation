import tkinter as tk
from tkinter import messagebox, ttk
import os
from datetime import datetime

# --- بخش اول: کلاس‌ها (شیءگرایی) ---

class BaseEntity:
    """ والد """
    def __init__(self, identity):
        self._identity = identity

    def get_info(self):
        pass

class Room(BaseEntity):
    def __init__(self, r_no, r_type, price, cap, facilities):
        super().__init__(r_no)
        self.r_type = r_type
        self.price_per_night = float(price)
        self.cap = cap
        self.facilities = facilities

    def get_info(self): 
        return f"اتاق {self._identity} ({self.r_type}) | امکانات: {self.facilities} | شبی {self.price_per_night} ریال"

class User(BaseEntity):
    def __init__(self, fname, lname, user, pwd, credit=1000000):
        super().__init__(user)
        self.fname = fname
        self.lname = lname
        self.pwd = pwd
        self.credit = float(credit)

# --- بخش دوم: برنامه اصلی ---

class HotelApp:
    def __init__(self, root):
        self.root = root # ساخت زمینه 
        self.root.title("سامانه رزرواسیون هتل")
        self.root.geometry("550x650")
        
        self.users = {}
        self.rooms = []
        self.current_user = None
        
        # فایل‌ها
        self.u_file = "users.txt"
        self.r_file = "rooms.txt"
        self.res_file = "reserves.txt"
        
        self.load_data()
        """ خواندن اطلاعات فایل ها و وارد کردن انها در دیکشنری و لیست های مورد نظر """
        self.login_ui()
        """ کدهای گرافیکی مربوط به صفحه «ورود به سامانه» را اجرا می‌کند """

    def load_data(self):
        if os.path.exists(self.u_file):
            with open(self.u_file, "r", encoding="utf-8") as f:
                for line in f:
                    d = line.strip().split(",")
                    # چک کردن اینکه برای اینکه اطلاعات هر فرد شامل 5 بخش باشد
                    # پنج بخش شامل : 1 . نام 2 . نام خانوادگی 3 . نام کاربری 4 . رمز عبور 5 . اعتبار کاربر
                    if len(d) == 5:
                        self.users[d[2]] = User(d[0], d[1], d[2], d[3], d[4])

        if not os.path.exists(self.r_file):
            with open(self.r_file, "w", encoding="utf-8") as f:
                f.write("101,سوئیت,1500000,4,یخچال-اینترنت\n202,دوتخته,900000,2,تلویزیون\n303,تکتخته,500000,1,اینترنت")

        with open(self.r_file, "r", encoding="utf-8") as f:
            for line in f:
                d = line.strip().split(",")
                if len(d) == 5:
                    self.rooms.append(Room(d[0], d[1], d[2], d[3], d[4]))

    def clear_screen(self):
        """ اجازه می‌دهد بدون باز کردن پنجره‌های جدید، محتوای همان پنجره قبلی را عوض کنیم """
        # حذف کردن تمام دکمه 
        for w in self.root.winfo_children():
            w.destroy()

    # طراحی صفحه ی ورود
    def login_ui(self):
        self.clear_screen()
        ttk.Label(self.root, text="ورود به سامانه", font=("Tahoma", 14)).pack(pady=20)
        # frame باعث چیدمان بهتر و نمایش بهتر می شود مانند یک کادر نامرئی
        frame = ttk.Frame(self.root, padding=20)
        frame.pack() # .pack() باعث نمایش دادن دکمه ها/قطعه ها می شود

        ttk.Label(frame, text="نام کاربری:").pack()
        u_ent = ttk.Entry(frame)
        """ کادری که کاربر در آن‌ها تایپ می‌کند """
        u_ent.pack(pady=5)

        ttk.Label(frame, text="رمز عبور:").pack()
        p_ent = ttk.Entry(frame, show="*")
        """ کادری که کاربر در آن‌ها تایپ می‌کند """
        """ نمایش '*' هنگام وارد کردن رمز برای مخفی نگه داشتن آن """
        p_ent.pack(pady=5)

        def do_login():
            """ دکمه ی ورود """
            u, p = u_ent.get(), p_ent.get()
            if u in self.users and self.users[u].pwd == p:
                self.current_user = self.users[u]
                self.dashboard()
            else:
                messagebox.showerror("خطا", "اطلاعات اشتباه است")
                """ بالا  آمدن پنجره برای نمایش وارد کردن اطلاعات کاربر به صورت اشتباه """

        # به دکمه (مثلا ورود یا ثبت نام )، کاری که با زدن رویشان انجام می شود را متصل می کنیم command با استفاده از 
        ttk.Button(frame, text="ورود", command=do_login).pack(pady=10)
        ttk.Button(frame, text="ثبت نام", command=self.reg_ui).pack()

    def reg_ui(self):
        """ دکمه ی ثبت نام """
        self.clear_screen()
        ttk.Label(self.root, text="ثبت نام", font=("Tahoma", 14)).pack(pady=20)
        fields = ["نام", "نام خانوادگی", "نام کاربری", "رمز عبور"]
        ents = []
        for f in fields:
            ttk.Label(self.root, text=f).pack()
            e = ttk.Entry(self.root)
            """ کادری که کاربر در آن‌ها تایپ می‌کند """
            e.pack()
            ents.append(e)

        def save():
            d = [x.get() for x in ents]
            if "" in d: return 
            username = d[2]
            # چک کردن اینکه نام کاربری تکراری نباشد
            if username in self.users:
                messagebox.showerror("خطا", "این نام کاربری قبلاً توسط شخص دیگری انتخاب شده است!")
                return 
            self.users[username] = User(d[0], d[1], d[2], d[3])
            self.save_users()
            messagebox.showinfo("موفق", "ثبت‌نام با موفقیت انجام شد.")
            self.login_ui()

        ttk.Button(self.root, text="تایید", command=save).pack(pady=10)

    def dashboard(self):
        self.clear_screen()
        ttk.Label(self.root, text=f"خوش آمدید {self.current_user.fname}", font=("Tahoma", 12)).pack(pady=10)
        self.lbl_bal = ttk.Label(self.root, text=f"اعتبار: {self.current_user.credit} ریال")
        self.lbl_bal.pack()

        ttk.Button(self.root, text="رزرو اتاق", command=self.reserve_ui, width=25).pack(pady=10)
        ttk.Button(self.root, text="لیست رزروهای من", command=self.view_my_reserves, width=25).pack(pady=10) 
        ttk.Button(self.root, text="افزایش اعتبار", command=self.add_credit, width=25).pack(pady=10)
        ttk.Button(self.root, text="خروج", command=self.login_ui).pack(pady=20)

    def add_credit(self):
        """ دکمه ی افزایش اعتبار """
        self.current_user.credit += 500000
        self.save_users() 
        self.lbl_bal.config(text=f"اعتبار: {self.current_user.credit} ریال")
        """ متن را بدون رفرش کردن صفحه، آپدیت می‌کنیم .config() با متد """
        messagebox.showinfo("بانک", "اعتبار افزایش یافت")
        """ بالا آمدن پنجره برای نمایش افزایش اعتبار موفق """

    def reserve_ui(self):
        win = tk.Toplevel(self.root)
        """ یک پنجره جدید روی پنجره قبلی باز می شود """
        win.title("لیست اتاق‌ها")
        win.geometry("600x750")

        # --- بخش فیلترهای پیشرفته ---
        filter_frame = ttk.LabelFrame(win, text=" فیلتر جستجو ", padding=10)
        filter_frame.pack(fill="x", padx=10, pady=5)

        # ردیف اول: نوع و ظرفیت
        row1 = ttk.Frame(filter_frame)
        row1.pack(fill="x", pady=2) # fill="x" باعث میشود اندازه در صورت بزرگ شدن برنامه تغییر کند فقط به صورت افقی و در راستای همین محور
        ttk.Label(row1, text=" : نوع اتاق").pack(side="right")
        type_ent = ttk.Entry(row1, width=12); type_ent.pack(side="right", padx=5)
        ttk.Label(row1, text=" : حداقل ظرفیت").pack(side="right")
        cap_ent = ttk.Entry(row1, width=5); cap_ent.pack(side="right", padx=5)

        # ردیف دوم: بازه قیمتی
        row2 = ttk.Frame(filter_frame)
        row2.pack(fill="x", pady=2)
        ttk.Label(row2, text=" : قیمت از").pack(side="right")
        p_min_ent = ttk.Entry(row2, width=10); p_min_ent.pack(side="right", padx=5)
        ttk.Label(row2, text=" : تا").pack(side="right")
        p_max_ent = ttk.Entry(row2, width=10); p_max_ent.pack(side="right", padx=5)

        # ردیف سوم: فیلتر امکانات
        row3 = ttk.Frame(filter_frame)
        row3.pack(fill="x", pady=2)
        ttk.Label(row3, text=" : جستجوی امکانات ").pack(side="right")
        fac_ent = ttk.Entry(row3, width=30); fac_ent.pack(side="right", padx=5)

        ttk.Label(win, text="تاریخ ورود (Year-Month-Day):").pack()
        in_d = ttk.Entry(win); in_d.insert(0, "2026-05-01"); in_d.pack()
        """ کادری که کاربر در آن‌ها تایپ می‌کند """
        ttk.Label(win, text="تاریخ خروج (Year-Month-Day):").pack()
        out_d = ttk.Entry(win); out_d.insert(0, "2026-05-05"); out_d.pack()
        """ کادری که کاربر در آن‌ها تایپ می‌کند """

        #  لیست اتاق‌ها
        rooms_list_frame = ttk.Frame(win)
        rooms_list_frame.pack(fill="both", expand=True) # در صورت بزرگ کردن برنامه هم طول و عرض دکمه تغییر کند هم فضای میانی

        def check_collision(room_id, new_in, new_out):
            """ چک کردن تداخل تاریخ با رزروهای قبلی  """
            if not os.path.exists(self.res_file): return False # رزروی وجود ندارد پس تداخلی وجود ندارد
            
            with open(self.res_file, "r", encoding="utf-8") as f:
                for line in f:
                    d = line.strip().split(",")
                    # اگر شماره اتاق یکی بود، تاریخ‌ها را چک کن
                    if d[1] == room_id:
                        old_in = datetime.strptime(d[2], "%Y-%m-%d")
                        old_out = datetime.strptime(d[3], "%Y-%m-%d")
                        # چک کردن عدم تداخل
                        if (new_in < old_out) and (new_out > old_in):
                            """ اگر تاریخ شروعِ جدید قبل از پایانِ قدیم باشد، و تاریخ پایانِ جدید بعد از شروعِ قدیم باشد، یعنی این دو بازه با هم برخورد کرده‌اند """
                            return True
            return False

        def confirm_book(room):
            """ دکمه ی رزرو """
            try:
                d1 = datetime.strptime(in_d.get(), "%Y-%m-%d")
                d2 = datetime.strptime(out_d.get(), "%Y-%m-%d")
                """ متن تبدیل به شیء قابل محاسبه می شود strptime با متد """
                days = (d2 - d1).days
                
                if days <= 0:
                    messagebox.showerror("خطا", "تاریخ اشتباه است")
                    """ بالا آمدن پنجره برای نمایش خطا """
                    return

                # چک کردن تداخل تاریخ 
                if check_collision(room._identity, d1, d2):
                    messagebox.showerror("خطا", "این اتاق در این تاریخ قبلاً رزرو شده است")
                    return

                total = days * room.price_per_night
                if days > 7: total *= 0.9

                if self.current_user.credit >= total:
                    self.current_user.credit -= total
                    self.save_users()
                    with open(self.res_file, "a", encoding="utf-8") as f:
                        f.write(f"{self.current_user._identity},{room._identity},{in_d.get()},{out_d.get()},فعال\n")
                    self.lbl_bal.config(text=f"اعتبار: {self.current_user.credit} ریال")
                    """ متن را بدون رفرش کردن صفحه، آپدیت می‌کنیم .config() با متد """
                    messagebox.showinfo("موفق", f"رزرو شد. هزینه: {total}")
                    """ بالا آمدن پنجره برای نمایش رزرو موفق """
                    win.destroy()
                else:
                    messagebox.showwarning("خطا", "اعتبار کم است")
                    """ بالا آمدن پنجره برای نمایش خطای نبود اعتبار کافی """
            except:
                messagebox.showerror("خطا", "فرمت تاریخ اشتباه است")
                """ بالا آمدن پنجره برای نمایش خطا در وارد کردن تاریخ """

        def show_rooms():
            """ نمایش اتاق‌ها با قابلیت فیلترهای چندگانه """
            # اول لیست قبلی را پاک کن
            for w in rooms_list_frame.winfo_children():
                w.destroy()
            
            # دریافت مقادیر فیلتر
            f_type = type_ent.get().strip()
            f_cap = cap_ent.get().strip()
            f_min = p_min_ent.get().strip()
            f_max = p_max_ent.get().strip()
            f_fac = fac_ent.get().strip()

            for r in self.rooms:
                """ لیست اتاق ها را می سازد ، حتی اگر بیشتر از صد اتاق در فایل باشد """
                
                # فیلتر بر اساس نوع
                if f_type != "" and f_type not in r.r_type: continue
                
                # فیلتر بر اساس ظرفیت
                if f_cap != "":
                    try:
                        if int(r.cap) < int(f_cap): continue
                    except: pass
                
                # فیلتر بر اساس قیمت (کف و سقف)
                if f_min != "":
                    try:
                        if r.price_per_night < float(f_min): continue
                    except: pass
                if f_max != "":
                    try:
                        if r.price_per_night > float(f_max): continue
                    except: pass

                # فیلتر بر اساس امکانات 
                if f_fac != "" and f_fac not in r.facilities: continue

                # نمایش اتاق در صورت عبور از تمام فیلترها
                f = ttk.Frame(rooms_list_frame, padding=10)
                f.pack(fill="x")
                ttk.Label(f, text=r.get_info()).pack(side="right")
                ttk.Button(f, text="رزرو", command=lambda x=r: confirm_book(x)).pack(side="left") # دستور را نگه می‌دارد تا زمان کلیک برسد lambda

        # دکمه اعمال فیلترهای پیشرفته
        ttk.Button(filter_frame, text="جستجوی هوشمند", command=show_rooms).pack(pady=5)
        show_rooms() # بارگذاری اولیه لیست

    def view_my_reserves(self):
        """ نمایش لیست رزروها با قوانین لغو و بروزرسانی وضعیت """
        win = tk.Toplevel(self.root)
        win.title("سوابق رزرو من") # نوار بالای پنجره (کنار دکمه ضربدر و مینیمایز)
        win.geometry("650x500") # سایز پنجره
        ttk.Label(win, text="لیست رزروهای ثبت شده شما", font=("Tahoma", 11, "bold")).pack(pady=10)
        
        if not os.path.exists(self.res_file):
            """ چک می کند که آیا فایل رزروی وجود دارد یا خیر """
            ttk.Label(win, text="هیچ رزروی یافت نشد.").pack()
            return

        all_reserves = []
        with open(self.res_file, "r", encoding="utf-8") as f:
            for line in f:
                row = line.strip().split(",")
                if len(row) == 5: all_reserves.append(row)

        now = datetime.now()
        count = 0
        # idx : شماره ردیف (از صفر شروع می‌شود)
        # d : محتوای آن ردیف (مثلاً اطلاعات یک رزرو)
        for idx, d in enumerate(all_reserves):
            #  دیتای هر سطر: 1. نام کاربری ، 2. اتاق ، 3. تاریخ ورود ، 4. تاریخ خروج ، 5. وضعیت اتاق
            if d[0] == self.current_user._identity:
                count += 1
                in_date = datetime.strptime(d[2], "%Y-%m-%d")
                out_date = datetime.strptime(d[3], "%Y-%m-%d")
                status = d[4]

                # ۱. بروزرسانی خودکار وضعیت به تکمیل شده
                if status == "فعال" and now > out_date:
                    status = "تکمیل شده"
                    all_reserves[idx][4] = "تکمیل شده"

                # ۲. ایجاد کادر برای هر سطر رزرو (این بخش همیشه باید نمایش داده شود)
                f_row = ttk.Frame(win, padding=10, relief="groove")
                f_row.pack(fill="x", padx=10, pady=5)
                
                info_text = f" {count}- اتاق: {d[1]} | از: {d[2]} تا: {d[3]} | وضعیت: {status}"
                ttk.Label(f_row, text=info_text).pack(side="right")

                # ۳. منطق دکمه لغو (فقط اگر وضعیت فعال بود و تاریخ ورود نگذشته بود)
                if status == "فعال" and now < in_date:
                    def cancel_res(r_idx=idx, start_d=in_date, room_id=d[1], end_d=out_date):
                        # پیدا کردن قیمت برای برگشت وجه
                        price = 0
                        for r in self.rooms:
                            if r._identity == room_id:
                                price = r.price_per_night
                                break
                        
                        total = (end_d - start_d).days * price
                        # محاسبه ۴۸ ساعت
                        hours_left = (start_d - datetime.now()).total_seconds() / 3600
                        
                        refund = total if hours_left >= 48 else total * 0.5
                        
                        # اعمال در برنامه و فایل
                        self.current_user.credit += refund
                        all_reserves[r_idx][4] = "لغو شده"
                        
                        self.save_users()
                        with open(self.res_file, "w", encoding="utf-8") as f_save:
                            for r in all_reserves: f_save.write(",".join(r) + "\n")
                        
                        self.lbl_bal.config(text=f"اعتبار: {self.current_user.credit} ریال")
                        messagebox.showinfo("لغو شد", f"مبلغ {refund} ریال برگشت داده شد.")
                        win.destroy()
                        self.view_my_reserves()

                    ttk.Button(f_row, text="لغو رزرو", command=cancel_res).pack(side="left")
                
                elif status == "لغو شده":
                    ttk.Label(f_row, text="غیرقابل تغییر", foreground="red").pack(side="left")
                elif status == "تکمیل شده":
                    ttk.Label(f_row, text="پایان یافته", foreground="green").pack(side="left")

        # ذخیره تغییرات وضعیت (مثل تکمیل شده‌ها)
        with open(self.res_file, "w", encoding="utf-8") as f_save:
            for r in all_reserves: f_save.write(",".join(r) + "\n")

        if count == 0:
            ttk.Label(win, text="لیست شما خالی است.").pack()

    def save_users(self):
        """ می‌نویسد users.txt وجود دارد را برمی‌دارد و در فایل self.users تمام اطلاعاتی که الان در رم کامپیوتر و در دیکشنری """
        with open(self.u_file, "w", encoding="utf-8") as f:
            for u in self.users.values():
                f.write(f"{u.fname},{u.lname},{u._identity},{u.pwd},{u.credit}\n")

if __name__ == "__main__":
    root = tk.Tk() #قابِ اصلی برای قرارگیری دکمه‌ها و فیلترها
    app = HotelApp(root) # کلید ها و پنجره هایی که قبل تر نوشته شده کدشون رو نمایش میده 
    root.mainloop() # حلقه بی‌نهایت ایجاد می‌کند که پنجره را باز نگه می‌دارد 