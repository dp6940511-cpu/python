#include<iostream.h>
#include<conio.h>
void main()
{
	int a=0,b=1,c,n;
	clrscr();

	cout<<"Enter n : ";
	cin>>n;

	while(a<=n)
	{
		cout<<"  "<<a;
		c=a+b;
		a=b;
		b=c;
	}


getch();
}