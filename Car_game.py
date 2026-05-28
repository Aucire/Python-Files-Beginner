print("""
    THIS IS A CAR GAME.
    INPUT 1. START TO PUT THE CAR IN MOTION.
          2. STOP TO STOP THE CAR
          3. HELP FOR IN GAME HELP
""")
motion = 'stop'
while True:
    user = input("INPUT >>")
    user = user.upper()  
    if user == 'START' and motion=='stop':
       motion = 'moving'
       print('''
            YOU HAVE SET THE CAR IN MOTION....
            >>>>>>>>>>>>>>>>>>>>>>>>
             ''')
       
    elif user == 'START' and motion=='moving':
       motion = 'moving'
       print('''THE CAR IA ALREADY IN MOTION....
                >>>>>>>>>>>>>>>>>>>>>>>>
             ''')
       
    elif user == 'STOP' and motion=='moving':
        motion = 'stop'
        print('''
            YOU HAVE SUCCESSFULLY STOPPED THE CAR.
              ''')
        
    elif user == 'STOP' and motion=='stop':
        motion = 'stop'
        print('''
            THE CAR HAS NOT STARTED YET....!
              ''')
    elif user =='HELP':
            print(''' 
            INPUT ~START TO PUT THE CAR IN MOTION.
                  ~STOP TO STOP THE CAR
        ''')     
    else:
        print("YOUR INPUT WAS NOT RECOGNIZED.")
        
         
    
    

