import string
import random
from kivy.app import App
from kivy.uix.gridlayout import GridLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput




class GeneratePassword(GridLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        #region configuration 
        self.rows = 2 
        self.cols = 2

        #endregion
        # region getting password lenght
        self.add_widget(Label(text = 'Password Lenght'))
        self.p_l = TextInput(multiline = False)
        self.add_widget(self.p_l)
        #endregion
        #region generating passeword
        self.generator = Button(text = "Generate your password")
        self.generator.bind(on_press = self.generate)
        self.add_widget(self.generator)
        #endregion
        #region password field
        self.password = TextInput(text = " " ,use_handles=True,readonly = True)
        self.add_widget(self.password)
        from kivy.core.clipboard import Clipboard


        #endregion 
        
    def generate(self,Instance):
        uppercase = list(string.ascii_uppercase)
        lowercase = list(string.ascii_lowercase)
        digits = list(string.digits)
        PW = []
        password_lenght = int(self.p_l.text)
        for i in range(0,password_lenght):
            PW.append(random.choice([random.choice(uppercase),random.choice(lowercase),random.choice(digits)]))

        self.password.text = "".join(PW)

        


        






class MyApp(App):

    def build(self):
        return GeneratePassword()


if __name__ == "__main__":
   MyApp().run()














