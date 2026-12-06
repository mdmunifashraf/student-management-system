import matplotlib.pyplot as plt
import pandas as pd

print("===STUDENT MANAGEMENT SYSTEM===\n")
print("1 for adding student")
print("2 for displaying student")
print("3 for searching student")
print("4 for updating any student")
print("5 for deleting any student")
print("6 for ranking the students according to their gpa ")
print("7 for getting the class report")
print("8 for subject based analysis")
print("9 for getting report of selected student")
print("10 to exit\n")

students = []

class sow:
    def plot_subject_pie(self, students_list, subject, title):
        v = pd.DataFrame(students_list)
        counts = [0, 0, 0, 0, 0]
        for n in v[subject]:
            if 0 <= n <= 20:
                counts[0] += 1
            elif 20 < n <= 40:
                counts[1] += 1
            elif 40 < n <= 60:
                counts[2] += 1
            elif 60 < n <= 80:
                counts[3] += 1
            else:
                counts[4] += 1
        plt.pie(counts, labels=["0-20", "20-40", "40-60", "60-80", "80-100"])
        plt.title(title)
        plt.show()

    def rank(self, students_list):
        h = pd.DataFrame(students_list)
        b_bins = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
        plt.hist(h["gpa"], bins=b_bins)
        plt.xticks(b_bins)
        plt.xlim(0, 10)
        plt.xlabel("range of gpa")
        plt.ylabel("no. of students")
        plt.title("gpa distribution of students")
        plt.show()

    def showmath(self, students_list):
        self.plot_subject_pie(students_list, "maths", "maths analysis")

    def showchem(self, students_list):
        self.plot_subject_pie(students_list, "chem", "chemistry analysis")

    def showai(self, students_list):
        self.plot_subject_pie(students_list, "ai", "ai analysis")

    def showplc(self, students_list):
        self.plot_subject_pie(students_list, "plc", "plc analysis")

    def showmech(self, students_list):
        self.plot_subject_pie(students_list, "mech", "mechanical analysis")

x=sow()

while True:                                 
    ch = int(input("enter your choice: "))
    if ch == 1:
        print("add the student selected")
        stuid = int(input("enter student id in 3 digits: "))
        d = 0
        for a in students:
            if a["id"] == stuid:
                print("student is already existing")
                d += 1
                break
        if d > 0:
            continue
        name = input("enter the name: ")
        m1 = float(input("enter marks for maths: "))
        m2 = float(input("enter marks for chemistry: "))
        m3 = float(input("enter marks for plc: "))
        m4 = float(input("enter marks for ai: "))
        m5 = float(input("enter marks for mechanical: "))
        total = m1 + m2 + m3 + m4 + m5
        gpa = (m1 * 4 + m2 * 4 + m3 * 4 + m4 * 3 + m5 * 3) / 180
        student = {
            "id": stuid,
            "name": name,
            "maths": m1,
            "chem": m2,
            "plc": m3,
            "ai": m4,
            "mech": m5,
            "total": total,
            "gpa": gpa,
        }
        students.append(student)
        print("student added successfully")
        print()

    elif ch == 2:
        print("display the student selected")
        if not students:
            print("no students available")
            continue
        df = pd.DataFrame(students)
        print(df.to_string(index=False))

    elif ch == 3:
        print("search the student selected")
        idsearch = int(input("enter the id to be searched"))
        found = False
        for i in students:
            if i["id"] == idsearch:
                print("student found")
                cf = pd.DataFrame([i])
                print(cf.to_string(index=False))
                found = True
                break
        if not found:
            print("student not here")
        print()

    elif ch == 4:
        print("update the student selected")
        updateid = int(
            input("enter the id of student whose detail has to be updated: ")
        )
        found = False
        for j in students:
            if j["id"] == updateid:
                print("student found")
                newname = input("enter the new name: ")
                newm1 = float(input("enter new marks for maths: "))
                newm2 = float(input("enter new marks for chemistry: "))
                newm3 = float(input("enter new marks for plc: "))
                newm4 = float(input("enter new marks for ai: "))
                newm5 = float(input("enter marks for mechanical: "))
                print()
                newtotal = newm1 + newm2 + newm3 + newm4 + newm5
                newgpa = (
                    newm1 * 4 + newm2 * 4 + newm3 * 4 + newm4 * 3 + newm5 * 3
                ) / 180
                j["name"] = newname
                j["maths"] = newm1
                j["chem"] = newm2
                j["plc"] = newm3
                j["ai"] = newm4
                j["mech"] = newm5
                j["total"] = newtotal
                j["gpa"] = newgpa
                found = True
                break
        if not found:
            print("student does not exist")
        print()

    elif ch == 5:
        print("delete the student selected")
        delsearch = int(input("enter the id: "))
        found = False
        for k in students:
            if k["id"] == delsearch:
                print("student found and deleted\n")
                students.remove(k)
                found = True
                break
        if not found:
            print("student not here\n")

    elif ch == 6:
        if not students:
            print("no students available\n")
            continue
        tf = pd.DataFrame(students)
        tf = tf.sort_values(by="gpa", ascending=False)
        print("sorted by rank")
        print(tf.to_string(index=False))
        print()

    elif ch == 7:
        if not students:
            print("no students available\n")
            continue
        k = pd.DataFrame(students)
        index = k["gpa"].idxmax()
        print("average gpa is ", k["gpa"].mean())
        print("highest scorer is ", k.loc[index, "name"])
        for b_stu in students:
            if (
                b_stu["gpa"] > 5
                and b_stu["maths"] > 20
                and b_stu["chem"] > 20
                and b_stu["mech"] > 20
                and b_stu["plc"] > 20
                and b_stu["ai"] > 20
            ):
                print(b_stu["name"], " has passed")
            else:
                print(b_stu["name"], " has failed")
        x.rank(students)
        print()

    elif ch == 8:
        if not students:
            print("no students available")
            continue
        b = pd.DataFrame(students)
        index1 = b["maths"].idxmax()
        print("highest scorer in maths: ", b.loc[index1, "name"])
        print("average score in maths: ", b["maths"].mean())
        index2 = b["chem"].idxmax()
        print("highest scorer in chemistry: ", b.loc[index2, "name"])
        print("average score in chemistry: ", b["chem"].mean())
        index3 = b["ai"].idxmax()
        print("highest scorer in ai: ", b.loc[index3, "name"])
        print("average score in ai: ", b["ai"].mean())
        index4 = b["plc"].idxmax()
        print("highest scorer in plc: ", b.loc[index4, "name"])
        print("average score in plc: ", b["plc"].mean())
        index5 = b["mech"].idxmax()
        print("highest scorer in mech: ", b.loc[index5, "name"])
        print("average score in mech: ", b["mech"].mean())
        x.showplc(students)
        x.showai(students)
        x.showchem(students)
        x.showmath(students)
        x.showmech(students)
        print()

    elif ch == 9:
        if not students:
                    print("no students available")
                    continue
        b = pd.DataFrame(students)
        i1 = b["maths"].mean()
        i2 = b["chem"].mean()
        i3 = b["mech"].mean()
        i4 = b["plc"].mean()
        i5 = b["ai"].mean()
        s = int(input("enter the id of selected student: "))
        sdata = b[b["id"] == s]
        if sdata.empty:
            print("student not here")
            continue
        sdata = sdata.iloc[0]
        print(sdata["name"],"analysis")
        if sdata["maths"] > i1:
            print("Maths: Above average")
        else:
            print("Maths: Below or equal to average")
        if sdata["chem"] > i2:
            print("Chemistry: Above average")
        else:
            print("Chemistry: Below or equal to average")
        if sdata["mech"] > i3:
            print("Mechanics: Above average")
        else:
            print("Mechanics: Below or equal to average")
        if sdata["plc"] > i4:
            print("PLC: Above average")
        else:
            print("PLC: Below or equal to average")
        if sdata["ai"] > i5:
            print("AI: Above average")
        else:
            print("AI: Below or equal to average")
        print()

    elif ch == 10:
        print("exiting the program")
        break

    else:
        print("invalid choice") #explain the code and the heading of ppt should be what
