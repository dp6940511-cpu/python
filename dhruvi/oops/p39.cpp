#include<iostream.h>
#include<conio.h>

void power(int a, int b, int ans)
{
    	if(b==0)
    	{
        	cout<<"Power = "<<ans;
        	return;
    	}

    	power(a, b-1, ans*a);
}

void main()
{
    	int a, b;

    	clrscr();

    	cout<<"Enter a: ";
    	cin>>a;

    	cout<<"Enter b: ";
    	cin>>b;

    	power(a, b, 1);

getch();
}