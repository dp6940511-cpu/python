#include<stdio.h>
#include<conio.h>
#include<iostream.h>

class first
{
	public:
	int r,cnt,n;
	long rev;
	void get(int t)
	{
		cnt=0;
		rev=0;
		while(t!=0)
		{
			r=t%2;
			cout<<"\nrem : "<<r;
			rev=rev*10+r;
			t=t/2;
			cnt++;
		}
	}
	void disp(int t)
	{
		n=0;
		cout<<"\nDecimal to Binary : ";
		cout<<"\n"<<t<<" : "<<" ";
		for(int i=0;i<cnt;i++)
		{
			n=rev%10;
			cout<<n;
			rev=rev/10;
		}
	}
};

void main()
{
	int dec,t;
	clrscr();

	cout<<"Enter Decimal No. : ";
	cin>>dec;
	t=dec;

	first f;
	f.get(t);
	f.disp(t);

getch();
}
