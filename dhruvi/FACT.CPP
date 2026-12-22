#include<iostream.h>
#include<conio.h>
void main()
{
	int n,i,fact=1;
	clrscr();

	cout<<"Enter n : ";
	cin>>n;

	for(i=1;i<=n;i++)
	{
		fact=fact*i;
	}

	cout<<"factorial : "<<fact;

getch();
}