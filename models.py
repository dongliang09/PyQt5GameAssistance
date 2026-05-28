

class GameAccount:
    def __init__(self, hwnd, name, career='', level=1, taskInProgress='', tasksInQueue=[]):
        self.hwnd= hwnd
        self.name = name    
        self.breed = career  
        self.level = level
        self.taskInProgress = taskInProgress
        self.tasksInQueue = tasksInQueue
        