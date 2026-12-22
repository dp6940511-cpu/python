#include<iostream.h>
#include<conio.h>
void main()
{
	int c,a,b,x;
	clrscr();

	cout<<"A : ";
	cin>>a;
	cout<<"\nB : ";
	cin>>b;

	cout<<"\nEnter choice : ";
	cin>>c;

	switch(c)
	{
		case 1:
			x=a+b;
			cout<<"\nsum = "<<x;
			break;
		case 2:
			x=a-b;
			cout<<"\nsub = "<<x;
			break;
		case 3:
			x=a*b;
			cout<<"\nmul = "<<x;
			break;
		case 4:
			x=a/b;
			cout<<"\ndiv = "<<x;
			break;
		default:
			cout<<"Enter right choice";
	}

getch();
}