#include<iostream.h>
#include<conio.h>
void main()
{
	int y;
	clrscr();

	cout<<"Year : ";
	cin>>y;

	if(y%4==0)
	{
		cout<<"\nLeap year";
	}
	else
	{
		cout<<"\nnot leap year";
	}

getch();
}