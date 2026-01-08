import streamlit as st
from student_results import studentMarks

data = {
    101: studentMarks("Jhon Will Smith",101,{"Telugu":85,"Hindi":78,"English":92,"Maths":88,"Science":76,"Social":81}),
    102: studentMarks("Emma stone",102,{"Telugu":75,"Hindi":68,"English":82,"Maths":78,"Science":86,"Social":71})
}

st.title("Student Result Portal")
name = st.text_input("Enter Student Name")
id = st.number_input("Enter Student ID")
if st.button("show Result"):
    if id in data:
        st.write("Student Name:", name)
        st.write("Student ID:", id)
        student = data[id]
        table=[]
        sno=1
        grades= student.grade()
        for subject in student.marks:
            table.append({
                "SNO":sno,
                "Subject": subject,
                "Marks":student.marks[subject],
                "Grade":grades[subject]
            })
            sno +=1
        st.table(table)
        st.write("Total Marks:",student.totalMarks())
        st.write("Average Marks:",student.averageMarks())
        st.write("Final Grade:",student.fingrade())
    else:
        st.write("Student not found!")






