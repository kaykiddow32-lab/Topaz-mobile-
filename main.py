from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.spinner import Spinner
from kivy.core.window import Window

Window.clearcolor = (0.05, 0.05, 0.08, 1)

class TopazApp(App):
    def build(self):
        layout = BoxLayout(orientation='vertical', padding=20, spacing=15)

        title = Label(text='TOPAZ MOBILE', font_size=34, bold=True, size_hint_y=0.15)
        subtitle = Label(text='AI Video Enhancer', font_size=16, size_hint_y=0.08)
        self.status = Label(text='No video selected', font_size=18)

        self.model = Spinner(
            text='Proteus - General',
            values=('Proteus - General', 'Artemis - Sharp', 'Iris - Faces', 'Gaia - Upscale'),
            size_hint_y=0.12
        )
        self.quality = Spinner(
            text='1080p',
            values=('720p', '1080p', '1440p', '4K'),
            size_hint_y=0.12
        )

        pick_btn = Button(text='PICK VIDEO', size_hint_y=0.12)
        pick_btn.bind(on_press=self.pick_video)

        enhance_btn = Button(text='ENHANCE VIDEO', size_hint_y=0.12)
        enhance_btn.bind(on_press=self.enhance)

        for w in [title, subtitle, self.status, self.model, self.quality, pick_btn, enhance_btn]:
            layout.add_widget(w)
        return layout

    def pick_video(self, instance):
        self.status.text = 'Picker will work in the APK build'

    def enhance(self, instance):
        self.status.text = f'{self.model.text} -> {self.quality.text}'

if __name__ == '__main__':
    TopazApp().run()