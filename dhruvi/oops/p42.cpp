#include<iostream.h>
#include<conio.h>

void main()
{
    	int a, b, temp;
    	int *p1, *p2;

    	clrscr();

    	cout<<"Enter a: ";
    	cin>>a;

    	cout<<"Enter b: ";
    	cin>>b;

    	p1 = &a;
    	p2 = &b;

    	temp = *p1;
    	*p1 = *p2;
    	*p2 = temp;

    	cout<<"A = "<<a;
    	cout<<"\nB = "<<b;

getch();
}