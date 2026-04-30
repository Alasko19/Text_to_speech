import pyttsx3

engine = pyttsx3.init()

# set properties
engine.setProperty("rate", 170) #speed of speech
engine.setProperty("volume", 1.0) # volume(0.0 to 1.0)

# speak
engine.say("This is an example of speech synthesis in Engine.")
engine.runAndWait()