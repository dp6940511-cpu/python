#include<iostream.h>
#include<conio.h>
int sum(int n)
{
	if(n==0)
	{
		return 0;
	}
	else
	{
		return n+sum(n-1);
	}
}

void main()
{
	int n;
	clrscr();

	cout<<"Enter a number: ";
	cin>>n;

	cout<<"Sum from 1 to "<<n<<" = "<<sum(n);

getch();
}