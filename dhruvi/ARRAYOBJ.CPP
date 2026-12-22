#include<iostream.h>
#include<conio.h>
class first
{
	public:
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
	int i,n;
	clrscr();
	first f[100];

	cout<<"\n n :";
	cin>>n;

	for(i=0;i<n;i++)
	{
		f[i].get();
		f[i].disp();
	}

getch();
}