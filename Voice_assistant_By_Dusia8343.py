import tkinter as tk
from tkinter import ttk, scrolledtext
import speech_recognition as sr
import pyttsx3
import os
import webbrowser
import time
import threading
from datetime import datetime
import random
import pyautogui

class VoiceAssistant:
    def __init__(self, root):
        self.root = root
        self.setup_ui()
        
        self.tts_engine = pyttsx3.init()
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()
        
        self.is_listening = False
        self.is_speaking = False
        self.setup_voice()
        
    def setup_voice(self):
        voices = self.tts_engine.getProperty('voices')
        if voices:
            self.tts_engine.setProperty('voice', voices[0].id)
        self.tts_engine.setProperty('rate', 180)
        self.tts_engine.setProperty('volume', 0.8)
        
    def setup_ui(self):
        self.root.title("Голосовой Ассистент")
        self.root.geometry("900x700")
        self.root.configure(bg='#2c3e50')
        
        main_frame = tk.Frame(self.root, bg='#2c3e50')
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        title_label = tk.Label(main_frame, text="🎤 ГОЛОСОВОЙ АССИСТЕНТ", 
                              font=('Arial', 20, 'bold'),
                              bg='#2c3e50', fg='#ecf0f1')
        title_label.pack(pady=10)
        
        # Добавлена надпись By Dusia8343
        author_label = tk.Label(main_frame, text="By Dusia8343", 
                               font=('Arial', 10, 'italic'),
                               bg='#2c3e50', fg='#95a5a6')
        author_label.pack(pady=2)
        
        self.status_label = tk.Label(main_frame, text="Статус: Ожидание", 
                                   font=('Arial', 12),
                                   bg='#2c3e50', fg='#bdc3c7')
        self.status_label.pack(pady=5)
        
        button_frame = tk.Frame(main_frame, bg='#2c3e50')
        button_frame.pack(pady=10)
        
        self.start_btn = tk.Button(button_frame, text="🎙️ СТАРТ", 
                                 font=('Arial', 14, 'bold'),
                                 bg='#27ae60', fg='white',
                                 width=12, height=2,
                                 command=self.start_listening)
        self.start_btn.pack(side=tk.LEFT, padx=5)
        
        self.stop_btn = tk.Button(button_frame, text="⏹️ СТОП", 
                                font=('Arial', 14, 'bold'),
                                bg='#e74c3c', fg='white',
                                width=12, height=2,
                                state=tk.DISABLED,
                                command=self.stop_listening)
        self.stop_btn.pack(side=tk.LEFT, padx=5)
        
        self.commands_btn = tk.Button(button_frame, text="📋 КОМАНДЫ", 
                                    font=('Arial', 14, 'bold'),
                                    bg='#3498db', fg='white',
                                    width=12, height=2,
                                    command=self.show_commands)
        self.commands_btn.pack(side=tk.LEFT, padx=5)
        
        log_frame = tk.Frame(main_frame, bg='#34495e')
        log_frame.pack(fill=tk.BOTH, expand=True, pady=10)
        
        tk.Label(log_frame, text="Журнал событий:", font=('Arial', 12, 'bold'),
                bg='#34495e', fg='#ecf0f1').pack(anchor='w', padx=10, pady=5)
        
        self.log_text = scrolledtext.ScrolledText(log_frame, 
                                                bg='#1a252f', fg='#ecf0f1',
                                                font=('Consolas', 10),
                                                wrap=tk.WORD, height=8)
        self.log_text.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        commands_frame = tk.Frame(main_frame, bg='#2c3e50')
        commands_frame.pack(fill=tk.X, pady=10)
        
        tk.Label(commands_frame, text="Быстрые команды:", font=('Arial', 12, 'bold'),
                bg='#2c3e50', fg='#ecf0f1').pack()
        
        commands = [
            "🕐 Время", "📅 Дата", "🌐 Браузер", "🎵 Spotify",
            "📺 YouTube", "🔒 Блокировка", "🔍 Поиск", "🎭 Шутка"
        ]
        
        cmd_frame = tk.Frame(commands_frame, bg='#2c3e50')
        cmd_frame.pack(pady=5)
        
        for i, cmd in enumerate(commands):
            btn = tk.Button(cmd_frame, text=cmd, font=('Arial', 9),
                          bg='#3498db', fg='white', padx=5,
                          command=lambda c=cmd: self.quick_command(c))
            btn.grid(row=i//4, column=i%4, padx=3, pady=2, sticky='ew')
            
        for i in range(4):
            cmd_frame.columnconfigure(i, weight=1)
    
    def show_commands(self):
        commands_window = tk.Toplevel(self.root)
        commands_window.title("📋 Список всех команд")
        commands_window.geometry("600x700")
        commands_window.configure(bg='#2c3e50')
        
        # Добавлена надпись By Dusia8343 в окно команд
        author_label = tk.Label(commands_window, text="By Dusia8343", 
                               font=('Arial', 9, 'italic'),
                               bg='#2c3e50', fg='#95a5a6')
        author_label.pack(pady=5)
        
        notebook = ttk.Notebook(commands_window)
        notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Основные команды
        basic_frame = tk.Frame(notebook, bg='#2c3e50')
        notebook.add(basic_frame, text="🎯 ОСНОВНЫЕ")
        
        basic_commands = """
        🔊 ПРОСТО СКАЖИ ЭТИ ФРАЗЫ:

        • "Привет" - приветствие
        • "Время" - текущее время  
        • "Дата" - текущая дата
        • "Пока" - прощание
        • "Спасибо" - благодарность

        🖥️ СИСТЕМА:
        • "Выключи компьютер" - выключить ПК
        • "Перезагрузка" - перезагрузить ПК  
        • "Блокировка" - заблокировать компьютер
        • "Открой проводник" - открыть проводник
        • "Открой диспетчер задач" - диспетчер задач
        • "Открой параметры" - параметры Windows

        🌐 ИНТЕРНЕТ:
        • "Браузер" - открыть Google
        • "YouTube" - открыть YouTube
        • "Spotify" - включить Spotify
        • "Почта" - открыть Gmail
        • "Новости" - открыть новости
        • "Найди [запрос]" - поиск в Google
        """
        
        basic_text = scrolledtext.ScrolledText(basic_frame, bg='#1a252f', fg='#ecf0f1',
                                             font=('Arial', 11), wrap=tk.WORD)
        basic_text.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        basic_text.insert(tk.END, basic_commands)
        basic_text.config(state=tk.DISABLED)
        
        # Spotify команды
        spotify_frame = tk.Frame(notebook, bg='#2c3e50')
        notebook.add(spotify_frame, text="🎵 SPOTIFY")
        
        spotify_commands = """
        🎵 SPOTIFY КОМАНДЫ:

        • "Spotify" или "Спотифай" - открыть/включить Spotify
        • "Включи музыку" - воспроизведение
        • "Пауза" - пауза музыки
        • "Следующий трек" - следующий трек
        • "Предыдущий трек" - предыдущий трек
        • "Громче" - увеличить громкость
        • "Тише" - уменьшить громкость
        • "Повтори трек" - повтор текущего трека
        • "Перемешай" - включить перемешивание
        """
        
        spotify_text = scrolledtext.ScrolledText(spotify_frame, bg='#1a252f', fg='#ecf0f1',
                                               font=('Arial', 11), wrap=tk.WORD)
        spotify_text.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        spotify_text.insert(tk.END, spotify_commands)
        spotify_text.config(state=tk.DISABLED)
        
        # YouTube команды
        youtube_frame = tk.Frame(notebook, bg='#2c3e50')
        notebook.add(youtube_frame, text="📺 YOUTUBE")
        
        youtube_commands = """
        📺 YOUTUBE КОМАНДЫ:

        • "YouTube" или "Ютуб" - открыть YouTube
        • "Ютуб пауза" - пауза видео
        • "Ютуб играть" - продолжить видео  
        • "Ютуб перемотай 10" - перемотка на 10 сек вперед
        • "Ютуб назад 10" - перемотка на 10 сек назад
        • "Ютуб скорость 2" - скорость 2x
        • "Ютуб скорость 1.5" - скорость 1.5x
        • "Ютуб скорость 1" - нормальная скорость
        • "Ютуб следующий" - следующее видео
        • "Ютуб предыдущий" - предыдущее видео
        • "Ютуб полноэкранный" - полный экран
        • "Ютуб громче" - увеличить громкость
        • "Ютуб тише" - уменьшить громкость
        """
        
        youtube_text = scrolledtext.ScrolledText(youtube_frame, bg='#1a252f', fg='#ecf0f1',
                                               font=('Arial', 11), wrap=tk.WORD)
        youtube_text.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        youtube_text.insert(tk.END, youtube_commands)
        youtube_text.config(state=tk.DISABLED)

        # Браузер команды
        browser_frame = tk.Frame(notebook, bg='#2c3e50')
        notebook.add(browser_frame, text="🌐 БРАУЗЕР")
        
        browser_commands = """
        🌐 БРАУЗЕР КОМАНДЫ:

        • "Браузер" - открыть браузер
        • "Новая вкладка" - открыть новую вкладку
        • "Закрыть вкладку" - закрыть текущую вкладку
        • "Следующая вкладка" - переключить на следующую вкладку
        • "Предыдущая вкладка" - переключить на предыдущую вкладку
        • "Обновить страницу" - обновить текущую страницу
        • "Назад" - вернуться на предыдущую страницу
        • "Вперед" - перейти вперед по истории
        • "Закрыть браузер" - закрыть браузер
        """
        
        browser_text = scrolledtext.ScrolledText(browser_frame, bg='#1a252f', fg='#ecf0f1',
                                               font=('Arial', 11), wrap=tk.WORD)
        browser_text.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        browser_text.insert(tk.END, browser_commands)
        browser_text.config(state=tk.DISABLED)
        
        close_btn = tk.Button(commands_window, text="Закрыть", font=('Arial', 12, 'bold'),
                            bg='#e74c3c', fg='white', command=commands_window.destroy)
        close_btn.pack(pady=10)

    def quick_command(self, command):
        commands_map = {
            "🕐 Время": lambda: self.speak(self.get_time()),
            "📅 Дата": lambda: self.speak(self.get_date()),
            "🌐 Браузер": lambda: self.open_browser(),
            "🎵 Spotify": lambda: self.control_spotify("open"),
            "📺 YouTube": lambda: self.open_youtube(),
            "🔒 Блокировка": lambda: self.lock_pc(),
            "🔍 Поиск": lambda: self.search_dialog(),
            "🎭 Шутка": lambda: self.tell_joke()
        }
        
        if command in commands_map:
            commands_map[command]()

    def control_spotify(self, action, value=None):
        try:
            if action == "play":
                pyautogui.press('playpause')
                return "Включаю Spotify"
            elif action == "pause":
                pyautogui.press('playpause')
                return "Пауза в Spotify"
            elif action == "next":
                pyautogui.press('nexttrack')
                return "Следующий трек"
            elif action == "previous":
                pyautogui.press('prevtrack')
                return "Предыдущий трек"
            elif action == "volume_up":
                pyautogui.press('volumeup')
                return "Громкость увеличена"
            elif action == "volume_down":
                pyautogui.press('volumedown')
                return "Громкость уменьшена"
            elif action == "shuffle":
                pyautogui.hotkey('ctrl', 's')
                return "Перемешивание включено"
            elif action == "repeat":
                pyautogui.hotkey('ctrl', 'r')
                return "Повтор включен"
            elif action == "open":
                os.system("start spotify:")
                return "Открываю Spotify"
        except Exception as e:
            return f"Ошибка Spotify: {str(e)}"

    def control_youtube(self, action, value=None):
        try:
            if action == "play":
                pyautogui.press('k')
                return "Воспроизведение YouTube"
            elif action == "pause":
                pyautogui.press('k')
                return "Пауза YouTube"
            elif action == "skip":
                presses = int(value) // 10 if value else 1
                for _ in range(presses):
                    pyautogui.press('l')
                return f"Перемотано на {value} секунд" if value else "Перемотка вперед"
            elif action == "rewind":
                presses = int(value) // 10 if value else 1
                for _ in range(presses):
                    pyautogui.press('j')
                return f"Перемотано назад на {value} секунд" if value else "Перемотка назад"
            elif action == "fullscreen":
                pyautogui.press('f')
                return "Полноэкранный режим"
            elif action == "volume_up":
                pyautogui.press('up')
                return "Громкость увеличена"
            elif action == "volume_down":
                pyautogui.press('down')
                return "Громкость уменьшена"
            elif action == "next_video":
                pyautogui.hotkey('shift', 'n')
                return "Следующее видео"
            elif action == "previous_video":
                pyautogui.hotkey('shift', 'p')
                return "Предыдущее видео"
            elif action == "speed":
                if value:
                    pyautogui.click(500, 500)
                    time.sleep(0.1)
                    pyautogui.press('s')
                    time.sleep(0.5)
                    
                    speeds = {"0.25": 1, "0.5": 2, "0.75": 3, "1": 4, "1.25": 5, "1.5": 6, "1.75": 7, "2": 8}
                    speed_str = str(value)
                    if speed_str in speeds:
                        current_pos = 4
                        target_pos = speeds[speed_str]
                        moves = target_pos - current_pos
                        
                        if moves > 0:
                            pyautogui.press('down', presses=moves)
                        elif moves < 0:
                            pyautogui.press('up', presses=abs(moves))
                        
                        pyautogui.press('enter')
                        return f"Скорость установлена на {value}x"
                    else:
                        return "Недопустимая скорость"
        except Exception as e:
            return f"Ошибка YouTube: {str(e)}"

    def control_browser(self, action):
        try:
            if action == "new_tab":
                pyautogui.hotkey('ctrl', 't')
                return "Новая вкладка открыта"
            elif action == "close_tab":
                pyautogui.hotkey('ctrl', 'w')
                return "Вкладка закрыта"
            elif action == "next_tab":
                pyautogui.hotkey('ctrl', 'tab')
                return "Следующая вкладка"
            elif action == "previous_tab":
                pyautogui.hotkey('ctrl', 'shift', 'tab')
                return "Предыдущая вкладка"
            elif action == "refresh":
                pyautogui.hotkey('ctrl', 'r')
                return "Страница обновлена"
            elif action == "back":
                pyautogui.hotkey('alt', 'left')
                return "Назад"
            elif action == "forward":
                pyautogui.hotkey('alt', 'right')
                return "Вперед"
            elif action == "close_browser":
                pyautogui.hotkey('alt', 'f4')
                return "Браузер закрывается"
        except Exception as e:
            return f"Ошибка браузера: {str(e)}"

    def open_task_manager(self):
        try:
            pyautogui.hotkey('ctrl', 'shift', 'esc')
            return "Открываю диспетчер задач"
        except Exception as e:
            return f"Ошибка: {str(e)}"

    def open_settings(self):
        try:
            pyautogui.hotkey('win', 'i')
            return "Открываю параметры Windows"
        except Exception as e:
            return f"Ошибка: {str(e)}"
    
    def open_explorer(self):
        os.system("explorer")
        self.speak("Открываю проводник")
    
    def open_email(self):
        webbrowser.open("https://gmail.com")
        self.speak("Открываю почту")
    
    def open_news(self):
        webbrowser.open("https://news.google.com")
        self.speak("Открываю новости")
    
    def tell_joke(self):
        jokes = [
            "Почему программисты путают Хэллоуин и Рождество? Потому что Oct 31 == Dec 25!",
            "Как называется баран, который программирует? Баран-кодер!",
            "Почему Python стал таким популярным? Потому что у него есть змеиное очарование!",
            "Что сказал один бит другому? Давай держаться вместе!",
        ]
        joke = random.choice(jokes)
        self.speak(joke)
    
    def search_dialog(self):
        search_window = tk.Toplevel(self.root)
        search_window.title("Поиск в интернете")
        search_window.geometry("300x120")
        search_window.configure(bg='#2c3e50')
        
        tk.Label(search_window, text="Что найти в интернете?", 
                bg='#2c3e50', fg='white', font=('Arial', 11)).pack(pady=10)
        
        search_entry = tk.Entry(search_window, width=30, font=('Arial', 12))
        search_entry.pack(pady=5)
        search_entry.focus()
        
        def do_search():
            query = search_entry.get()
            if query:
                self.search_web(query)
                self.speak(f"Ищу {query}")
                search_window.destroy()
        
        btn_frame = tk.Frame(search_window, bg='#2c3e50')
        btn_frame.pack(pady=5)
        
        tk.Button(btn_frame, text="Найти", command=do_search, 
                 bg='#3498db', fg='white', font=('Arial', 10)).pack(side=tk.LEFT, padx=5)
        
        tk.Button(btn_frame, text="Отмена", command=search_window.destroy,
                 bg='#95a5a6', fg='white', font=('Arial', 10)).pack(side=tk.LEFT, padx=5)
        
        search_entry.bind('<Return>', lambda e: do_search())
    
    def log_message(self, message):
        timestamp = datetime.now().strftime("%H:%M:%S")
        self.log_text.insert(tk.END, f"[{timestamp}] {message}\n")
        self.log_text.see(tk.END)
        self.root.update()
    
    def speak(self, text):
        if self.is_speaking:
            return
            
        self.is_speaking = True
        self.log_message(f"Ассистент: {text}")
        
        def speak_thread():
            try:
                self.tts_engine.say(text)
                self.tts_engine.runAndWait()
            except Exception as e:
                self.log_message(f"Ошибка синтеза речи: {e}")
            finally:
                self.is_speaking = False
        
        threading.Thread(target=speak_thread, daemon=True).start()
    
    def listen(self):
        try:
            with self.microphone as source:
                self.recognizer.adjust_for_ambient_noise(source, duration=0.5)
                self.log_message("Слушаю...")
                audio = self.recognizer.listen(source, timeout=10, phrase_time_limit=8)
            
            text = self.recognizer.recognize_google(audio, language="ru-RU").lower()
            self.log_message(f"Распознано: {text}")
            return text
            
        except sr.WaitTimeoutError:
            self.log_message("Таймаут ожидания команды")
            return ""
        except sr.UnknownValueError:
            self.log_message("Речь не распознана")
            return ""
        except Exception as e:
            self.log_message(f"Ошибка распознавания: {e}")
            return ""
    
    def process_command(self, command):
        command = command.lower().strip()
        self.log_message(f"Обработка: {command}")
        
        # Базовые команды
        if any(word in command for word in ['привет', 'здравствуй', 'hello']):
            greetings = ["Привет!", "Здравствуйте!", "Приветствую!", "Здорово!", "Рад вас слышать!"]
            return random.choice(greetings)
            
        elif any(word in command for word in ['пока', 'до свидания']):
            farewells = ["До свидания!", "Пока!", "Удачи!", "Был рад помочь!"]
            return random.choice(farewells)
            
        elif any(word in command for word in ['время', 'час', 'времени']):
            return self.get_time()
            
        elif any(word in command for word in ['дата', 'число', 'день']):
            return self.get_date()
            
        elif any(word in command for word in ['браузер', 'интернет']):
            self.open_browser()
            return "Открываю браузер"

        # Команды браузера
        elif any(word in command for word in ['новая вкладка', 'открой вкладку']):
            return self.control_browser("new_tab")
            
        elif any(word in command for word in ['закрой вкладку', 'закрыть вкладку']):
            return self.control_browser("close_tab")
            
        elif any(word in command for word in ['следующая вкладка', 'следующую вкладку']):
            return self.control_browser("next_tab")
            
        elif any(word in command for word in ['предыдущая вкладка', 'предыдущую вкладку']):
            return self.control_browser("previous_tab")
            
        elif any(word in command for word in ['обнови страницу', 'обновить страницу']):
            return self.control_browser("refresh")
            
        elif any(word in command for word in ['назад']):
            return self.control_browser("back")
            
        elif any(word in command for word in ['вперед']):
            return self.control_browser("forward")
            
        elif any(word in command for word in ['закрой браузер', 'закрыть браузер']):
            return self.control_browser("close_browser")
            
        # Системные команды
        elif any(word in command for word in ['диспетчер задач', 'открой диспетчер']):
            return self.open_task_manager()
            
        elif any(word in command for word in ['параметры', 'настройки windows']):
            return self.open_settings()
            
        elif any(word in command for word in ['проводник', 'explorer']):
            self.open_explorer()
            return "Открываю проводник"
            
        elif any(word in command for word in ['выключи', 'shutdown']) and 'компьютер' in command:
            return self.shutdown_pc()
            
        elif any(word in command for word in ['перезагрузка', 'reboot']):
            return self.reboot_pc()
            
        elif any(word in command for word in ['блокировка', 'lock']):
            self.lock_pc()
            return "Блокирую систему"
            
        # Spotify команды
        elif any(word in command for word in ['spotify', 'спотифай', 'спотифа']):
            if any(word in command for word in ['включи', 'запусти', 'play']):
                return self.control_spotify("play")
            elif any(word in command for word in ['пауза', 'останови', 'стоп']):
                return self.control_spotify("pause")
            elif any(word in command for word in ['дальше', 'следующий']):
                return self.control_spotify("next")
            elif any(word in command for word in ['назад', 'предыдущий']):
                return self.control_spotify("previous")
            elif any(word in command for word in ['громче']):
                return self.control_spotify("volume_up")
            elif any(word in command for word in ['тише']):
                return self.control_spotify("volume_down")
            elif any(word in command for word in ['повтор']):
                return self.control_spotify("repeat")
            elif any(word in command for word in ['перемешай']):
                return self.control_spotify("shuffle")
            elif any(word in command for word in ['открой']):
                return self.control_spotify("open")
            else:
                return self.control_spotify("play")
                
        # YouTube команды
        elif any(word in command for word in ['youtube', 'ютуб', 'видео']):
            if any(word in command for word in ['пауза', 'останови']):
                return self.control_youtube("pause")
            elif any(word in command for word in ['играть', 'продолжи', 'воспроизведение']):
                return self.control_youtube("play")
            elif 'перемотай' in command:
                numbers = [int(s) for s in command.split() if s.isdigit()]
                seconds = numbers[0] if numbers else 10
                return self.control_youtube("skip", seconds)
            elif any(word in command for word in ['назад', 'rewind']):
                numbers = [int(s) for s in command.split() if s.isdigit()]
                seconds = numbers[0] if numbers else 10
                return self.control_youtube("rewind", seconds)
            elif 'скорость' in command:
                speed_values = [float(s) for s in command.replace(',', '.').split() 
                              if s.replace('.', '').replace(',', '').isdigit()]
                speed = speed_values[0] if speed_values else 1.0
                return self.control_youtube("speed", speed)
            elif any(word in command for word in ['дальше', 'следующий']):
                return self.control_youtube("next_video")
            elif any(word in command for word in ['назад видео', 'предыдущий']):
                return self.control_youtube("previous_video")
            elif any(word in command for word in ['полноэкранный', 'полный экран']):
                return self.control_youtube("fullscreen")
            elif any(word in command for word in ['громче']):
                return self.control_youtube("volume_up")
            elif any(word in command for word in ['тише']):
                return self.control_youtube("volume_down")
            else:
                self.open_youtube()
                return "Открываю YouTube"
                
        # Поиск
        elif any(word in command for word in ['найди', 'поиск', 'найти']):
            query = command.replace('найди', '').replace('поиск', '').replace('найти', '').strip()
            if query and len(query) > 2:
                self.search_web(query)
                return f"Ищу: {query}"
            else:
                return "Что искать?"
                
        # Почта и новости
        elif any(word in command for word in ['почта', 'gmail', 'email']):
            self.open_email()
            return "Открываю почту"
            
        elif any(word in command for word in ['новости', 'news']):
            self.open_news()
            return "Открываю новости"
                
        # Шутки и развлечения
        elif any(word in command for word in ['шутка', 'пошути']):
            return self.tell_joke_voice()
            
        elif any(word in command for word in ['случайное число']):
            num = random.randint(1, 100)
            return f"Случайное число: {num}"
            
        elif any(word in command for word in ['подбрось монетку', 'орел или решка']):
            result = random.choice(["Орёл", "Решка"])
            return f"Выпало: {result}"
            
        elif any(word in command for word in ['факт', 'интересный факт']):
            facts = [
                "Знаете ли вы, что сердце кита бьется всего 9 раз в минуту?",
                "Интересный факт: медузы бессмертны и могут возвращаться к молодости!",
                "Знаете ли вы, что первый компьютерный вирус был создан в 1983 году?",
                "Факт: у осьминога три сердца и голубая кровь!"
            ]
            return random.choice(facts)
            
        elif 'спасибо' in command:
            thanks = ["Пожалуйста!", "Всегда рад помочь!", "Обращайтесь!", "Не за что!"]
            return random.choice(thanks)
            
        # Неизвестная команда
        else:
            return "Не понял команду. Нажмите кнопку 'КОМАНДЫ' для списка команд"
    
    def tell_joke_voice(self):
        jokes = [
            "Почему программисты путают Хэллоуин и Рождество? Потому что Oct 31 == Dec 25!",
            "Как называется баран, который программирует? Баран-кодер!",
            "Почему Python стал таким популярным? Потому что у него есть змеиное очарование!",
            "Что сказал один бит другому? Давай держаться вместе!"
        ]
        return random.choice(jokes)
    
    def get_time(self):
        current_time = datetime.now().strftime("%H:%M")
        return f"Сейчас {current_time}"
    
    def get_date(self):
        current_date = datetime.now().strftime("%d.%m.%Y")
        return f"Сегодня {current_date}"
    
    def open_browser(self):
        webbrowser.open("https://google.com")
    
    def open_youtube(self):
        webbrowser.open("https://youtube.com")
    
    def shutdown_pc(self):
        response = "Выключаю компьютер через 60 секунд"
        os.system("shutdown /s /t 60")
        return response
    
    def reboot_pc(self):
        response = "Перезагружаю компьютер через 60 секунд"
        os.system("shutdown /r /t 60")
        return response
    
    def lock_pc(self):
        os.system("rundll32.exe user32.dll,LockWorkStation")
    
    def search_web(self, query):
        webbrowser.open(f"https://www.google.com/search?q={query}")
    
    def start_listening(self):
        self.is_listening = True
        self.start_btn.config(state=tk.DISABLED)
        self.stop_btn.config(state=tk.NORMAL)
        self.status_label.config(text="Статус: Активен", fg='#27ae60')
        self.log_message("Ассистент активирован")
        self.speak("Ассистент готов к работе! Скажите 'привет' или нажмите кнопку 'КОМАНДЫ'")
        
        def listen_loop():
            while self.is_listening:
                command = self.listen()
                if command and self.is_listening:
                    response = self.process_command(command)
                    if response:
                        self.speak(response)
                time.sleep(0.5)
        
        threading.Thread(target=listen_loop, daemon=True).start()
    
    def stop_listening(self):
        self.is_listening = False
        self.start_btn.config(state=tk.NORMAL)
        self.stop_btn.config(state=tk.DISABLED)
        self.status_label.config(text="Статус: Ожидание", fg='#bdc3c7')
        self.log_message("Ассистент остановлен")
        self.speak("Ассистент отключен")

def main():
    root = tk.Tk()
    app = VoiceAssistant(root)
    root.mainloop()

if __name__ == "__main__":
    main()