#include<iostream.h>
#include<conio.h>
class first
{
	int a,b,c;
	public:
	void get(int x,int y, int z)
	{
		a=x;
		b=y;
		c=z;
	}
	friend int sum(first f);
};
int sum(first f)
{
	return f.a+f.b+f.c;
}
void main()
{
	clrscr();

	first f;

	f.get(100,200,300);
	cout<<"sum = "<<sum(f);

getch();
}