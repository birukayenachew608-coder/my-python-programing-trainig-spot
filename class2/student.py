class student {
    string name;
    int score;
    student (string name ,int score ){
        this.name =name ;
        this.score=score;

    }
    void displayResult() {
        if(score >= 50){
            system.out.println(name + "" +score);

        }
    }
}
public class main{
    public static void main(string[]args){
        student s1=new student("marta",78);
        student s2=new student ("dawit",64);
        student s3=new student ("abebe",45);
        student s4=new student("helen",90);
        student s5=new student("hana",38);
        s1.displayResult();
        s2.displayResult();
        s3.displayResult();
        s4.displayResult();
        s5.displayResult();

    }
}