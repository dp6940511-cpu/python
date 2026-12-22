#include<iostream.h>
#include<conio.h>
class first
{
	public:
	int a;
	static int b;
	void get()
	{
		b++;
	}
	void disp()
	{
		cout<<"\nB : "<<b;
	}
};
int first :: b=0;
void main()
{
	clrscr();
	first f,f1;

	f.get();
	f.disp();

	f1.get();
	f1.disp();

getch();
}