from kivy.app import App
from kivy.uix.label import Label
from kivy.uix.gridlayout import GridLayout
from kivy.uix.textinput import  TextInput
from kivy.uix.button import Button
from kivy.uix.boxlayout import BoxLayout



class Addition(GridLayout):
    
    def __init__(self, **kwargs):
        super(Addition,self).__init__(**kwargs)
        self.rows = 3
        self.cols = 2
        # region Getting numbers
        self.add_widget(Label(text='number1'))
        self.firstNumber = TextInput(multiline = False)
        self.add_widget(self.firstNumber)
        self.add_widget(Label(text='number2'))
        self.secondNumber = TextInput(multiline = False)
        self.add_widget(self.secondNumber)
        # endregion

        layout = BoxLayout(orientation='vertical')
         # region Addition


        self.addition = Button(text = "Addition")
        self.addition.bind(on_press=self.Addition)
         # endregion
         # region multiplication
        self.multiplication = Button(text = "Multiplication")
        self.multiplication.bind(on_press=self.Multiplication)

         # endregion
         # region Delete
        self.delete = Button(text = "Delete")
        self.delete.bind(on_press=self.Supprimer)
        # endregion
        # region bouton

        layout.add_widget(self.addition)
        layout.add_widget(self.multiplication)
        layout.add_widget(self.delete)
        #endregion
        self.add_widget(layout)
        self.Reponse = Label(text = "0")
        self.add_widget(self.Reponse)



    def Supprimer(self, Instance):
        self.Reponse.text = "0"

    def Addition(self, Instance):
        NumberOne = int(self.firstNumber.text)
        NumberTwo = int(self.secondNumber.text)
        resultat: float = NumberOne + NumberTwo
        reponse = str(resultat)
        self.Reponse.text = reponse
    
    def Multiplication(self, Instance):
        NumberOne = int(self.firstNumber.text)
        NumberTwo = int(self.secondNumber.text)
        resultat: float = NumberOne * NumberTwo
        reponse = str(resultat)
        self.Reponse.text = reponse
        
        
 

class MyApp(App):

    def build(self):
        return Addition()
    
if __name__ == "__main__":
   MyApp().run()
    
