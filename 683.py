def print_error():
    print(f"Not fulfilled\nDone")   

def print_success():
    print(f"Successfully\nDone")

def main():
    try:
        print('Hello, World!')
        print_success()
    except Exception as e:
        print_error()
    try:
        print(36+51)
        print_success()
    except Exception as e:
        print_error()
    try:
        print(2 + 'a')
        print_success()
    except Exception as e:
        print_error()


if __name__ == "__main__":
    main()
