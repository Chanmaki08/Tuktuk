import tkinter as tk
from tkinter import messagebox, ttk
import math

def calculate():
    try:
        level = int(entry_level.get())
        levels = {1: 5500, 2: 5800, 3: 6100, 4: 6400, 5: 6700, 6: 7000}
        
        if level not in levels:
            messagebox.showerror("Алдаа", "Level 1-6 хооронд байх ёстой!")
            return
            
        hourly_wage = levels[level]
        
        # Сонгосон ачааллын хувийг авах (Жишээ нь: "20%" -> 0.20)
        stress_pct_str = combo_stress.get().replace("%", "")
        stress_rate = float(stress_pct_str) / 100
        
        # Ээлжийн өгөгдөл (Нийт цаг, Шөнийн цаг)
        shifts_data = {
            "Амрах": (0, 0),
            "08-16 (Өглөө)": (8, 0),
            "16-00 (Орой)": (8, 2),
            "00-08 (Шөнө)": (8, 6)
        }

        total_hours = 0
        night_hours = 0
        work_days = 0

        # Бүх 7 өдрийн combo-нууд
        all_combos = [combo_fri, combo_sat, combo_sun, combo_mon, combo_tue, combo_wed, combo_thu]
        
        for combo in all_combos:
            shift = combo.get()
            h, n = shifts_data[shift]
            total_hours += h
            night_hours += n
            if h > 0:
                work_days += 1

        if work_days == 0:
            messagebox.showwarning("Анхаар", "Ядаж нэг өдрийн ээлжийг сонгоно уу!")
            return

        # 1. Үндсэн цалин ба Шөнийн нэмэгдэл
        base_pay = total_hours * hourly_wage
        night_bonus = night_hours * hourly_wage * 0.56
        
        # 2. Ачааллын нэмэгдэл (Сонгосон хувиар)
        stress_bonus = base_pay * stress_rate
        
        # 3. Унааны мөнгө
        transport_allowance = work_days * 2000
        
        # 4. Нийт бохир
        total_gross = base_pay + night_bonus + stress_bonus + transport_allowance
        
        # 5. Татвар (НДШ 11.5%, ХХОАТ 10%)
        ndsh = total_gross * 0.115
        taxable_income = total_gross - ndsh
        
        # Хэрэв Checkbox чагталсан бол 18,000₮ хөнгөлөлт хасна
        tax_discount = 18000 if var_tax_discount.get() else 0
        income_tax = (taxable_income * 0.10) - tax_discount
        if income_tax < 0: income_tax = 0
        
        net_salary = total_gross - ndsh - income_tax

        # Үр дүн харуулах
        lbl_res_info.config(text=f"Нийт: {work_days} өдөр | {total_hours}ц (Шөнө: {night_hours}ц)")
        lbl_res_base.config(text=f"Үндсэн + Шөнө: {base_pay + night_bonus:,.0f} ₮")
        lbl_res_stress.config(text=f"Ачааллын нэмэгдэл ({stress_pct_str}%): {stress_bonus:,.0f} ₮")
        lbl_res_trans.config(text=f"Унааны мөнгө: {transport_allowance:,.0f} ₮")
        lbl_res_gross.config(text=f"НИЙТ ЦАЛИН: {total_gross:,.0f} ₮", fg="#632E8C")
        lbl_res_net.config(text=f"БОДИТ ЦАЛИН: {net_salary:,.0f} ₮", fg="#96C11F")

    except ValueError:
        messagebox.showerror("Алдаа", "Мэдээллээ шалгана уу!")

# --- GUI Setup ---
root = tk.Tk()
root.title("CU Salary Pro - Weekly cutoff")
root.geometry("520x820")
root.configure(bg="#632E8C")

tk.Label(root, text="CU ЦАЛИНГИЙН ТӨЛӨВЛӨГЧ", fg="white", bg="#632E8C", font=("Arial", 14, "bold")).pack(pady=10)

# Тохиргооны хэсэг
frame_config = tk.Frame(root, bg="#632E8C")
frame_config.pack(pady=5)

tk.Label(frame_config, text="Level:", fg="white", bg="#632E8C").grid(row=0, column=0, padx=5)
entry_level = tk.Entry(frame_config, width=5, justify='center'); entry_level.insert(0, "1"); entry_level.grid(row=0, column=1)

tk.Label(frame_config, text="Ачааллын нэмэгдэл:", fg="white", bg="#632E8C").grid(row=0, column=2, padx=5)
combo_stress = ttk.Combobox(frame_config, values=["0%", "10%", "20%", "30%"], width=5, state="readonly")
combo_stress.set("20%"); combo_stress.grid(row=0, column=3)

# Ээлж сонгох хэсэг
frame_days = tk.LabelFrame(root, text="Ажлын хоногууд (Баасан - Пүрэв)", fg="white", bg="#632E8C", padx=10, pady=10)
frame_days.pack(padx=20, pady=10, fill="x")

options = ["Амрах", "08-16 (Өглөө)", "16-00 (Орой)", "00-08 (Шөнө)"]

def create_day_row(parent, label_text, row_num):
    tk.Label(parent, text=label_text, bg="#632E8C", fg="white").grid(row=row_num, column=0, sticky="w", pady=2)
    combo = ttk.Combobox(parent, values=options, state="readonly", width=18); combo.set("Амрах")
    combo.grid(row=row_num, column=1, pady=2, padx=10)
    return combo

combo_fri = create_day_row(frame_days, "Баасан (Өмнөх):", 0)
combo_sat = create_day_row(frame_days, "Бямба (Өмнөх):", 1)
combo_sun = create_day_row(frame_days, "Ням (Өмнөх):", 2)
tk.Label(frame_days, text="------------------------------------", bg="#632E8C", fg="white").grid(row=3, columnspan=2)
combo_mon = create_day_row(frame_days, "Даваа (Энэ):", 4)
combo_tue = create_day_row(frame_days, "Мягмар (Энэ):", 5)
combo_wed = create_day_row(frame_days, "Лхагва (Энэ):", 6)
combo_thu = create_day_row(frame_days, "Пүрэв (Энэ):", 7)

# Татварын хөнгөлөлт (Checkbox)
var_tax_discount = tk.BooleanVar()
tk.Checkbutton(root, text="Татварын хөнгөлөлт эдлэх (Сард 1 удаа)", variable=var_tax_discount, 
               bg="#632E8C", fg="white", selectcolor="#632E8C", activebackground="#632E8C").pack()

# Товч
btn_calc = tk.Button(root, text="ЦАЛИН БОДОХ", command=calculate, bg="#96C11F", fg="white", font=("Arial", 11, "bold"), pady=5)
btn_calc.pack(pady=10)

# Үр дүн
frame_res = tk.Frame(root, bg="white", padx=20, pady=15)
frame_res.pack(padx=20, pady=5, fill="both")

lbl_res_info = tk.Label(frame_res, text="Нийт: -", bg="white", font=("Arial", 9, "bold"))
lbl_res_info.pack()
lbl_res_base = tk.Label(frame_res, text="Үндсэн + Шөнө: -", bg="white"); lbl_res_base.pack(anchor="w")
lbl_res_stress = tk.Label(frame_res, text="Ачааллын нэмэгдэл: -", bg="white"); lbl_res_stress.pack(anchor="w")
lbl_res_trans = tk.Label(frame_res, text="Унааны мөнгө: -", bg="white"); lbl_res_trans.pack(anchor="w")
tk.Label(frame_res, text="----------------------------------", bg="white").pack()
lbl_res_gross = tk.Label(frame_res, text="НИЙТ ЦАЛИН: -", bg="white", font=("Arial", 11, "bold"))
lbl_res_gross.pack()
lbl_res_net = tk.Label(frame_res, text="БОДИТ ЦАЛИН: -", bg="white", font=("Arial", 13, "bold"))
lbl_res_net.pack(pady=5)

root.mainloop()