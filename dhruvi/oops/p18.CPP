#include<iostream.h>
#include<conio.h>
class first
{
	public:
	long d,pow,rev;

	void get(long bin)
	{
		pow=1;
		d=0;

		while(bin!=0)
		{
			rev=bin%10;
			dec=rev*pow+d;
			pow=pow*2;
			bin=bin/10;
		}
	}
	void disp()
	{
		cout<<"binary to decimal:"<<d;
	}

};
void main()
{
	long bin;
	clrscr();

	cout<<"enter binary number:" ;
	cin>>bin;

	first f;
	f.get(bin);
	f.disp();

getch();
}