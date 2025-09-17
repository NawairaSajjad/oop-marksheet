class MarkSheet:
    course1Marks = 0
    course2marks = 0
    course3marks = 0
    obtained = 0
    def ontainedMarks(self, course1,course2,course3):
     self.course1Marks = course1
     self.course2marks = course2
     self.course3marks = course3
     self.obtained = self.course1Marks + self.course2marks + self.course3marks
     print('your obtained marks: ',self.obtained)
     
    def percentage(self):
         percentange = self.obtained/300 * 100
         print('you have got ',round(percentange,2),'%')
    def grade(self):
        if self.obtained >= 240 :
            print("A grade")
        elif self.obtained >=210 and self.obtained<=239 :
            print("Grade B")
        elif self.obtained >= 180 and self.obtained<= 209:
            print("Grade C")
        else :
            print("Grade : F")  



obj = MarkSheet()
obj.ontainedMarks(20,30,50)
obj.percentage()
obj.grade()