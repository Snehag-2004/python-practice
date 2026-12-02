
class InvalidMarksError(Exception):
    pass


while True:

    try:
        name = input("Enter student name: ")

        assert name.strip() != "", "Name cannot be empty"

        marks = float(input("Enter marks: "))

        if marks < 0 or marks > 100:
            raise InvalidMarksError("Marks must be between 0 and 100")

        with open("student_records.txt", "a") as file:
            file.write(name + " - " + str(marks) + "\n")

        print("Record saved successfully!")

    except ValueError:
        print("Please enter numeric marks")

    except AssertionError as e:
        print(e)

    except InvalidMarksError as e:
        print(e)

    finally:
        print("Record processing completed")

    choice = input("Add another student? (yes/no): ")

    if choice.lower() != "yes":
        break
