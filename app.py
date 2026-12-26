from deep_translator import MyMemoryTranslator

print("Welcome to Language Translator!")

text = input("Enter English text: ")

translator = MyMemoryTranslator(source='en-US', target='mr-IN')

translated_text = translator.translate(text)

print("Marathi Translation:", translated_text)