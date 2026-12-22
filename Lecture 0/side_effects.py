emoticon = ":("

def main():
    global emoticon#in order to modify global variable
    say("Is anyone there?")
    emoticon = ":)"
    say("Oh, hi!")
    
def say(phrase):
    print(phrase + " " + emoticon)#Not a return value but a side effect

main()