#include<iostream.h>
#include<conio.h>
void main()
{
	int i,cnt=0,n;
	clrscr();

	cout<<"Enter n : ";
	cin>>n;

	while(i<=n)
	{
		if(n%i==0)
		{
			cnt++;
		}
		i++;
	}

	if(cnt<=2)
	{
		cout<<"Prime number";
	}
	else
	{
		cout<<"Not prime number";
	}

getch();
}