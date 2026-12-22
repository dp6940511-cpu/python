#include<iostream.h>
#include<conio.h>
void main()
{
	int a,i;
	clrscr();

	cout<<"Enter n : ";
	cin>>a;

	for(i=1;i<=10;i++)
	{
		cout<<"\n"<<a<<"x"<<i<<"="<<a*i;
	}

getch();
}