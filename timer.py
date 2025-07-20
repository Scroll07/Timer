import time
import tkinter as tk
import pygame
import os
from tkinter import ttk
import pydirectinput



#-----------------------------------ЗВУК ------------------------------------------------------------
pygame.mixer.init() #<------------- ЗВУК
script_directory = os.path.dirname(os.path.abspath(__file__))
sounds_folder_name = 'sounds'
notification_sound_file = 'notification.mp3'
way1_to_mp3 = os.path.join(script_directory, sounds_folder_name, notification_sound_file)
sound_of_maks = 'sound_of_maks.mp3'
way2_to_mp3 = os.path.join(script_directory, sounds_folder_name, sound_of_maks)    
#------------------------------------------------------------------------------------------


no_timer_label_exist = False
timer_ID = 1
list_of_timers = {}

def time_to_seconds():
    try:
        hours = int(entry_h.get()) * 3600
    except:
        hours = 0
    try:
        minutes = int(entry_m.get()) * 60
    except:
        minutes = 0
    try:
        seconds = int(entry_s.get()) 
    except:
        seconds = 0
    total_seconds = hours + minutes + seconds
    return total_seconds

def start_timer():
    total_seconds = time_to_seconds() 
    if total_seconds <= 0:
        return
    timer_is_starting()
    new_timer = ActiveTimer(scrollable_frame, total_seconds)
    hide_no_timers_label()

    #Удобство
    var_h.set('')
    var_m.set('')
    var_s.set('')
    entry_h.focus()

def timer_is_starting():
    #ДОП ОКНО С УВЕДОМЛЕНИЕМ ЧТО ТАЙМЕР ПОСТАВЛЕН
    x = window.winfo_pointerx() 
    y = window.winfo_pointery() 
    show_mess = tk.Toplevel()
    show_mess.geometry(f'175x60+{int(round(x-175/2, 0))}+{y-30}')
    label = tk.Label(show_mess, text='Таймер успешно поставлен!')
    label.pack()
    show_mess.resizable(False, False)
    window.after(3000, show_mess.destroy)

    #Звук
    play_sound(way1_to_mp3)

def play_sound(way_to_mp3):
    pygame.mixer.music.load(way_to_mp3)
    pygame.mixer.music.play()


#С ИНПУТА НА ИНПУТ
def on_field_change(var, next_widget, limit, *args):
    currect_text = var.get()
    if not currect_text: 
        return
    try:
        number = int(currect_text)
    except:
        var.set('')
        return
    if number > limit:
        var.set('')
        return
    if len(currect_text) >=2:
        next_widget.focus()

def binds(event):
    if event.keysym == 'e':
        try:
            notebook.select(notebook.index('current') + 1)
        except: return
    elif event.keysym == 'q':
        try:
            notebook.select(notebook.index('current') - 1)
        except: return
    current_input = window.focus_get()
    if event.keysym == 'd':
        for idx, input_widget in enumerate(list_of_inputs):
            if current_input == input_widget and idx < len(list_of_inputs) - 1:
                list_of_inputs[idx + 1].focus()
                return
    if event.keysym == 'a':
        for idx, input_widget in enumerate(list_of_inputs):
            if current_input == input_widget and idx > 0:
                list_of_inputs[idx - 1].focus()
                return


#1-------------------------------------------------
window = tk.Tk()

window.resizable(True, True)
x = window.winfo_pointerx() 
y = window.winfo_pointery()
window.geometry(f'450x150+{int(round(x-450/2, 0))}+{y-75}')

notebook = ttk.Notebook(window)

tab1_frame = ttk.Frame(notebook)
tab2_frame = ttk.Frame(notebook)
tab3_frame = ttk.Frame(notebook)
tab4_frame = ttk.Frame(notebook)
notebook.add(tab1_frame, text='Поставить таймер')
notebook.add(tab2_frame, text='Действующие таймеры')
notebook.add(tab3_frame, text='Секундомер')
notebook.add(tab4_frame, text='Бинды')

canvas = tk.Canvas(tab2_frame)
scrollbar = ttk.Scrollbar(tab2_frame, orient='vertical', command=canvas.yview)
scrollable_frame = ttk.Frame(canvas)
canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
canvas.configure(yscrollcommand=scrollbar.set)
canvas.pack(side="left", fill="both", expand=True)
scrollbar.pack(side="right", fill="y")
scrollable_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
canvas.bind("<MouseWheel>", lambda e: canvas.yview_scroll(int(-1*(e.delta/120)), "units"))

notebook.pack(expand=True, fill='both')
#(ВКЛАДКА 1 - Поставить таймер)
var_h = tk.StringVar()
var_m = tk.StringVar()
var_s = tk.StringVar()

entry_h = tk.Entry(tab1_frame, textvariable=var_h, highlightthickness=2, highlightbackground='gray', highlightcolor='green')
entry_m = tk.Entry(tab1_frame, textvariable=var_m, highlightthickness=2, highlightbackground='gray', highlightcolor='green')
entry_s = tk.Entry(tab1_frame, textvariable=var_s, highlightthickness=2, highlightbackground='gray', highlightcolor='green')
list_of_inputs = [entry_h, entry_m, entry_s]

label_h = tk.Label(tab1_frame, text="Часы:")
label_m = tk.Label(tab1_frame, text="Минуты:")
label_s = tk.Label(tab1_frame, text="Секунды:")

win_btn = tk.Button(tab1_frame, text = 'Начать', command = start_timer)
window.bind('<Return>', lambda event: start_timer())

var_h.trace_add("write", lambda *args: on_field_change(var_h, entry_m, 24))
var_m.trace_add("write", lambda *args: on_field_change(var_m, entry_s, 60))
var_s.trace_add("write", lambda *args: on_field_change(var_s, entry_s, 60))

win_btn.grid(row=2, column=1)

label_h.grid(row=0, column=0)
label_m.grid(row=0, column=1)
label_s.grid(row=0, column=2)

entry_h.grid(row=1, column=0)
entry_m.grid(row=1, column=1)
entry_s.grid(row=1, column=2)

entry_h.focus()
#--------------------БИНДЫ------------------------------------
for key in ('<a>', '<d>', '<q>', '<e>'):
    window.bind_all(key, binds)

#--------------------БИНДЫ-----------------------------------
#(ВКЛАДКА 2 - Действующие таймеры)
def sec_to_time(seconds):
    seconds = int(seconds)
    if seconds>3599:
        hours = seconds//3600
        seconds -= hours*3600
        mins = seconds//60
        seconds = seconds - mins*60
    else:
         hours=0
         mins = int(seconds//60)
         seconds = seconds - mins*60

    list_time = []
    if hours > 0:
        list_time.append(f'{hours}ч.')
    if mins>0:
        list_time.append(f'{mins}мин.')
    if seconds>0:
        list_time.append(f'{seconds}сек.')
    else:
        list_time.append('0сек.')
    result = f'Осталось ' + ' '.join(list_time)
    return result

        
label_no_timers = ttk.Label(scrollable_frame)
def show_no_timers_label():
    global no_timer_label_exist
    if not no_timer_label_exist:
        if len(list_of_timers)==0:
            label_no_timers.config(text='Действующих таймеров нет')
            label_no_timers.pack()
            no_timer_label_exist = True

def hide_no_timers_label():
    global no_timer_label_exist
    if no_timer_label_exist:
        label_no_timers.pack_forget()
        no_timer_label_exist = False

def update_all_timer_number():
    for idx, timer in enumerate(list_of_timers.values(), 1):
        try:
            if timer.label.winfo_exists():
                timer.timer_number = idx
                remaining_time = timer.end_time - time.time()
                timer.label.config(text=f'Таймер №{idx} ' + sec_to_time(remaining_time))
        except Exception as e:
            print(f"Ошибка при обновлении таймера: {e}")







class ActiveTimer:
    def __init__(self, master_frame, duration):
        self.is_active = True
        self.duration = duration
        self.end_time = time.time() + duration
        #--------------------------------------------------------------------------
        self.master_frame = master_frame
        self.frame = tk.Frame(self.master_frame)
        self.label = tk.Label(self.frame, text='Действующих таймеров нет')
        self.btn_end_timer = tk.Button(self.frame, text='Выключить', command=self.end_timer)#Команда для кнопки(функция которая заканчивает таймер))
        self.frame.pack()
        self.label.pack()
        self.btn_end_timer.pack()
        #--------------------------------------------------------------------------
        self.timer_id()
        update_all_timer_number()
        self.update()
        self.timer(self.duration)

    def update(self):
        remaining_time = self.end_time - time.time() #Оставшееся время(remaining_time)
        if remaining_time>0:
            self.frame.after(1000, self.update)
            self.label.config(text=f'Таймер №{self.timer_number} '+ sec_to_time(remaining_time))
        else:
            if self.timer_ID in list_of_timers:
                del list_of_timers[self.timer_ID]
            self.label.destroy()
            self.frame.destroy()
            show_no_timers_label()
            update_all_timer_number()
    
    def end_timer(self):
        self.is_active = False
        self.end_time = 0
        window.after_cancel(self.notification_id)
        if self.timer_ID in list_of_timers:
                del list_of_timers[self.timer_ID]
        self.label.destroy()
        self.frame.destroy()
        show_no_timers_label()
        update_all_timer_number()
        
    def timer(self, duration):
        if duration>60:
            str = f'Прошло {duration//60} мин и {duration%60} сек.'
        else:
            str = f'Прошло {duration} сек.'
        self.notification_id = window.after(duration*1000, lambda: self.show_timer(str))

    def show_timer(self, str):
        if not self.is_active:
            return
        x = window.winfo_pointerx() 
        y = window.winfo_pointery() 
        
        #Интерфейс
        popup_window = tk.Toplevel()
        popup_window.title('Таймер!')
        popup_window.geometry(f'300x100+{x-150}+{y-50}')
        label = tk.Label(popup_window, text = str)
        close_btn = tk.Button(popup_window, text = 'Выключить', command = popup_window.destroy)
        label.pack()
        close_btn.pack()
        popup_window.resizable(False, False)

        window.after(5000, popup_window.destroy)

        #Звук
        play_sound(way1_to_mp3)

    def timer_id(self):
        global timer_ID
        self.timer_ID = timer_ID
        timer_ID += 1
        list_of_timers[self.timer_ID] = self
#3---------------------------------------------------------
elapsed_time = 0
start_time = None
is_startwatch_running = False
def start_stopwach():
    global is_startwatch_running, start_time, elapsed_time
    if not is_startwatch_running:
        start_time = time.time()
        is_startwatch_running = True
        update_stopwatch()

def end_stopwatch():
    global is_startwatch_running, start_time, elapsed_time
    is_startwatch_running = False
    elapsed_time = 0
    label_secundamer.config(text='00.00.00')

def stop_stopwatch():
    global is_startwatch_running, start_time, elapsed_time
    if is_startwatch_running:
        is_startwatch_running = False
        elapsed_time += time.time() - start_time

def update_stopwatch():
    global is_startwatch_running, start_time, elapsed_time
    if is_startwatch_running:
        current_time = time.time() - start_time + elapsed_time
        label_secundamer.config(text=sec_to_time_stopwatch(current_time))
        window.after(200, update_stopwatch)

def sec_to_time_stopwatch(seconds):
    seconds = int(seconds)
    if seconds>3599:
        hours = seconds//3600
        seconds -= hours*3600
        mins = seconds//60
        seconds = seconds - mins*60
    else:
         hours=0
         mins = int(seconds//60)
         seconds = seconds - mins*60

    list_time = []
    if hours > 0:
        list_time.append(f'{hours}ч.')
    if mins>0:
        list_time.append(f'{mins}мин.')
    if seconds>0:
        list_time.append(f'{seconds}сек.')
    else:
        list_time.append('0сек.')
    result = f'Прошло ' + ' '.join(list_time)
    return result

label_secundamer = ttk.Label(tab3_frame, text='00.00.00')
btn_start = ttk.Button(tab3_frame, text='Старт', command=start_stopwach)
btn_pause = ttk.Button(tab3_frame, text='Пауза', command=stop_stopwatch)
btn_stop = ttk.Button(tab3_frame, text='Стоп', command=end_stopwatch)

label_secundamer.grid(row=0, column=1)
btn_start.grid(row=1, column=0)
btn_pause.grid(row=1, column=1)
btn_stop.grid(row=1, column=2)

#4-------------------------------------------------------------------------
#text_for_binds = ''
#label_for_binds = ttk.Label(tab4_frame, text=text_for_binds)
#def current_mouse_cords():
#    x = window.winfo_pointerx() 
#    y = window.winfo_pointery()
#    return x,y
#def direct_tonel1():
#    
#    pydirectinput.mouseDown('left')
#    pydirectinput.moveRel(0, 100)


















#window.withdraw()
window.mainloop()





















