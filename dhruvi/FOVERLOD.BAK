#include<iostream.h>
#include<conio.h>
class first
{
	public:
	int as,amin,amax,i;
	int sum(int a)
	{
		return a;
	}
	int sum(int a,int b)
	{
		return a+b;
	}
	int sum(int a,int b,int c)
	{
		return a+b+c;
	}
	int sum(int a,int b,int c,int d)
	{
		return a+b+c+d;
	}
	int sum(int a,int b,int c,int d,int e)
	{
		return a+b+c+d+e;
	}

	int min(int a)
	{
		return a;
	}
	int min(int a,int b)
	{
		if(a<b)
		{
			return a;
		}
		else
		{
			return b;
		}
	}
	int min(int a,int b,int c)
	{
		if(a<b && a<c)
		{
			return a;
		}
		else if(b<c)
		{
			return b;
		}
		else
		{
			return c;
		}
	}
	int min(int a,int b,int c,int d)
	{
		if(a<b && a<c && a<d)
		{
			return a;
		}
		else if(b<c && b<d)
		{
			return b;
		}
		else if(c<d)
		{
			return c;
		}
		else
		{
			return d;
		}
	}
	int min(int a,int b,int c,int d,int e)
	{
		if(a<b && a<c && a<d && a<e)
		{
			return a;
		}
		else if(b<c && b<d && b<e)
		{
			return b;
		}
		else if(c<d && c<e)
		{
			return c;
		}
		else if(d<e)
		{
			return d;
		}
		else
		{
			return e;
		}
	}
	int max(int a)
	{
		return a;
	}
	int max(int a,int b)
	{
		if(a>b)
		{
			return a;
		}
		else
		{
			return b;
		}
	}
	int max(int a,int b,int c)
	{
		if(a>b && a>c)
		{
			return a;
		}
		else if(b>c)
		{
			return b;
		}
		else
		{
			return c;
		}
	}
	int max(int a,int b,int c,int d)
	{
		if(a>b && a>c && a>d)
		{
			return a;
		}
		else if(b>c && b>d)
		{
			return b;
		}
		else if(c>d)
		{
			return c;
		}
		else
		{
			return d;
		}
	}
	int max(int a,int b,int c,int d,int e)
	{
		if(a>b && a>c && a>d && a>e)
		{
			return a;
		}
		else if(b>c && b>d && b>e)
		{
			return b;
		}
		else if(c>d && c>e)
		{
			return c;
		}
		else if(d>e)
		{
			return d;
		}
		else
		{
			return e;
		}
	}
	int arr_sum(int n, int arr[20])
	{
		as=0;
		for(i=0;i<n;i++)
		{
			as+=arr[i];
		}
		return as;
	}
	int arr_min(int n,int arr[20])
	{
		amin=arr[0];
		for(i=0;i<n;i++)
		{
			if(arr[i]<amin)
			{
				amin=arr[i];
			}
		}
		return amin;
	}
	int arr_max(int n,int arr[20])
	{
		amax=arr[0];
		for(i=0;i<n;i++)
		{
			if(arr[i]>amax)
			{
				amax=arr[i];
			}
		}
		return amax;
	}
};

void main()
{
	int ch,a,b,c,d,e,n,i,arr[20];
	clrscr();

	cout<<"n : ";
	cin>>n;
	first f;
	switch(n)
	{
		case 1:
			cout<<"A : ";
			cin>>a;
			cout<<"1. sum\n2. min\n3. max";
			cout<<"\nEnter your choice : ";
			cin>>ch;
			switch(ch)
			{
				case 1:
					cout<<"Sum : "<<f.sum(a);
					break;
				case 2:
					cout<<"Min : "<<f.min(a);
					break;
				case 3:
					cout<<"Max : "<<f.max(a);
					break;
				default:
					cout<<"Enter right choice...";
					break;
			}
			break;
		case 2:
			cout<<"A : ";
			cin>>a;
			cout<<"B : ";
			cin>>b;
			cout<<"1. sum\n2. min\n3. max";
			cout<<"\nEnter your choice : ";
			cin>>ch;
			switch(ch)
			{
				case 1:
					cout<<"Sum : "<<f.sum(a,b);
					break;
				case 2:
					cout<<"Min : "<<f.min(a,b);
					break;
				case 3:
					cout<<"Max : "<<f.max(a,b);
					break;
				default:
					cout<<"Enter right choice...";
					break;
			}
			break;
		case 3:
			cout<<"A : ";
			cin>>a;
			cout<<"B : ";
			cin>>b;
			cout<<"C : ";
			cin>>c;
			cout<<"1. sum\n2. min\n3. max";
			cout<<"\nEnter your choice : ";
			cin>>ch;
			switch(ch)
			{
				case 1:
					cout<<"Sum : "<<f.sum(a,b,c);
					break;
				case 2:
					cout<<"Min : "<<f.min(a,b,c);
					break;
				case 3:
					cout<<"Max : "<<f.max(a,b,c);
					break;
				default:
					cout<<"Enter right choice...";
					break;
			}
			break;
		case 4:
			cout<<"A : ";
			cin>>a;
			cout<<"b : ";
			cin>>b;
			cout<<"C : ";
			cin>>c;
			cout<<"D : ";
			cin>>d;
			cout<<"1. sum\n2. min\n3. max";
			cout<<"\nEnter your choice : ";
			cin>>ch;
			switch(ch)
			{
				case 1:
					cout<<"Sum : "<<f.sum(a,b,c,d);
					break;
				case 2:
					cout<<"Min : "<<f.min(a,b,c,d);
					break;
				case 3:
					cout<<"Max : "<<f.max(a,b,c,d);
					break;
				default:
					cout<<"Enter right choice...";
					break;
			}
			break;
		case 5:
			cout<<"A : ";
			cin>>a;
			cout<<"b : ";
			cin>>b;
			cout<<"C : ";
			cin>>c;
			cout<<"D : ";
			cin>>d;
			cout<<"E : ";
			cin>>e;
			cout<<"1. sum\n2. min\n3. max";
			cout<<"\nEnter your choice : ";
			cin>>ch;
			switch(ch)
			{
				case 1:
					cout<<"Sum : "<<f.sum(a,b,c,d,e);
					break;
				case 2:
					cout<<"Min : "<<f.min(a,b,c,d,e);
					break;
				case 3:
					cout<<"Max : "<<f.max(a,b,c,d,e);
					break;
				default:
					cout<<"Enter right choice...";
					break;
			}
			break;
		default:
			for(i=0;i<n;i++)
			{
				cout<<"arr["<<i<<"] : ";
				cin>>arr[i];
			}
			cout<<"1. sum\n2. min\n3. max";
			cout<<"\nEnter your choice : ";
			cin>>ch;
			switch(ch)
			{
				case 1:
					cout<<"Sum : "<<f.arr_sum(n,arr);
					break;
				case 2:
					cout<<"Min : "<<f.arr_min(n,arr);
					break;
				case 3:
					cout<<"Max : "<<f.arr_max(n,arr);
					break;
				default:
					cout<<"Enter right choice...";
					break;
			}
			break;
	}

getch();
}