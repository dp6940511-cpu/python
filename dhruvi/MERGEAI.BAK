#include<iostream.h>
#include<conio.h>
class A
{
	public:
	int a[20],b[20],i,n,n1;
	void get()
	{
		cout<<"N : ";
		cin>>n;
		cout<<"N1 : ";
		cin>>n1;

		for(i=0;i<n;i++)
		{
			cout<<"a["<<i<<"] : ";
			cin>>a[i];
		}

		cout<<"\n";

		for(i=0;i<n1;i++)
		{
			cout<<"b["<<i<<"] : ";
			cin>>b[i];
		}
	}
};

class B : public A
{
	public:
	int c[20];
	void merge()
	{
		for(i=0;i<n;i++)
		{
			c[i]=a[i];
		}

		for(i=0;i<n1;i++)
		{
			c[n+i]=b[i];
		}
	}
};

class C : public B
{
	public:
	int n2,j;
	void disp()
	{
		n2=n+n1;

		for(i=0;i<n2;i++)
		{
			cout<<"\nc["<<i<<"] : "<<c[i];
		}
	}
};

void main()
{
	clrscr();

	C m;
	m.get();
	m.merge();
	m.disp();
}