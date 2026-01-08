class studentMarks:
    def __init__(self,name,id,marks=None):
        self.name= name
        self.id= id
        self.marks= marks if marks is not None else {}
    def totalMarks(self):
        total = 0
        for i in self.marks:
            total += self.marks[i]
        return total
    def averageMarks(self):
        total=self.totalMarks()
        avg = total/len(self.marks)
        return avg
    def grade(self):
        subgrade={}
        for i in self.marks:
            if self.marks[i] >= 90:
                subgrade[i] = "A"
            elif 80 <= self.marks[i] < 90:
                subgrade[i] = "B"
            elif 70 <= self.marks[i] < 80:
                subgrade[i] = "C"
            elif 60 <= self.marks[i] < 70:
                subgrade[i] = "D"
            elif 50 <= self.marks[i] < 60:
                subgrade[i] = "E"
            else:
                subgrade[i] = "-"
        return subgrade
    def fingrade(self):
        avg = self.averageMarks()
        if avg >= 90:
            return "A"
        elif 80 <= avg < 90:
            return "B"
        elif 70 <= avg < 80:
            return "C"
        elif 60 <= avg < 70:
            return "D"
        elif 50 <= avg < 60:

            return "E"
        else:
            return "Fail"


# result = studentMarks("Jhon will smith",4213,{"Telugu":85,"Hindi":78,"English":92,"Maths":88,"Science":76,"Social":81})
# print("Student Name:",result.name)
# print("student id:",result.id)
# print("Student marks:",result.marks)
# print("Total marks:",result.totalMarks())
# print("Average marks:",result.averageMarks())
# print("Subject-wise grades:",result.grade())
# print("Final Grade:",result.fingrade())



