#include<iostream.h>
#include<conio.h>
class first
{
	public:
	int a[20],i,j,n,t;
	void get()
	{
		cout<<"n : ";
		cin>>n;
		for(i=0;i<n;i++)
		{
			cout<<"A["<<i<<"] = ";
			cin>>a[i];
		}
	}
	void cal()
	{
		t=0;
		for(i=0;i<n;i++)
		{
			for(j=i+1;j<n;j++)
			{
				if(a[i]>a[j])
				{
					t=a[i];
					a[i]=a[j];
					a[j]=t;
				}
			}
		}
	}
	void disp()
	{
		for(i=0;i<n;i++)
		{
			cout<<"\nA["<<i<<"] = "<<a[i];
		}
	}
};

void main()
{
	clrscr();

	first f;

	f.get();
	f.cal();
	f.disp();

getch();
}