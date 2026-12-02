from Module4.functions import rezultati

nr=int("41")    #typecast
print(type(nr))

print(str(False))
print(bool(21))

#try:
  #  with open('./xyx2135.py') as o:
  #      result = o.readlines()
 #       print(result)
#except FileNotFoundError as e:
 #   print('File nuk u gjet!')
#finally:
 #   o.close()


#try:
 #   print(50/0)
#except ZeroDivisionError as e:
 #   print('Ka ndodhur nje gabim gjate ekzekutimit')


#z=int('a3gaf5sh7') nuk funksionon
print(type(float('52.5')))

name=input("Enter your name:\n")
age=int(input(f"Please enter your age MR./Ms. {name}:\n"))
print(age)



def func(a,b):
    return a / b

try:
    rezultati=func(20, 0)
    print(rezultati)

except ZeroDivisionError as e:
    print("Ka ndodhur nje gabim gjate ekzekutimit")
finally:

    print("Programi perfundoi!")














