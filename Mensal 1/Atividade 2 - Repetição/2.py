def numero_primo(n:int)->bool:
    for i in range(2,n - 1):
        if(n % i == 0):
            return False
    return True

def main():
    count:int = 0;
    for n in range(2,100):
        if(numero_primo(n)):
            print(n)
            count += 1
        if(count == 10):
            break;   
main()
    