#include<iostream.h>
#include<conio.h>

void swap(int *a, int *b)
{
	int temp;

	temp = *a;
	*a = *b;
	*b = temp;
}

void main()
{
	int x, y;

	clrscr();

	cout<<"Enter first number: ";
	cin>>x;

	cout<<"Enter second number: ";
	cin>>y;

	swap(&x, &y)
	cout<<"X = "<<x<<"\n";
	cout<<"Y= "<<y;

    getch();
}