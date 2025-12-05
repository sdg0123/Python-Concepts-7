try:
  f = open("demofile.txt", "w")#w then there will no error not any output 
  try:
     f.write("hi i am here")
  except:
    print("Something went wrong when writing to the file")
  finally:
        f.close()
except:
    print("Something went wrong when opening the file")