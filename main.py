from controller import Controller
from view import View
from model import Model 

def main():
    model = Model()
    view = View(128, 128)
    controller = Controller(model, view)
 
    controller.start()

if __name__ == '__main__':
    main()
