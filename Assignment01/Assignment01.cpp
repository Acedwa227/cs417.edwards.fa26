// Adam Edwards
// CS417 Assignment 1


#include <iostream>
#include <cmath>

const double PI = 3.14159265358979323846;


// Point
class Point
{
private:
    double x = 0;
    double y = 0;

public:
    void setCoords(double x, double y);
    double getX() const;
    double getY() const;
};

void Point::setCoords(double xIn, double yIn)
{
    x = xIn;
    y = yIn;
}

double Point::getX() const
{
    return x;
}

double Point::getY() const
{
    return y;
}


// Rectangle
class Rectangle
{
private:
    double width = 2;
    double length = 3;
    Point position;

public:
    Rectangle(double w, double l)
    {
        width = w;
        length = l;
    }

    virtual void setWidth(double);
    virtual void setLength(double);
    void setPosition(double, double);

    double getWidth() const;
    double getLength() const;
    double getArea() const;
    double getPerimeter() const;
    Point getPosition() const;
};

void Rectangle::setWidth(double w)
{
    width = w;
}

void Rectangle::setLength(double l)
{
    length = l;
}

void Rectangle::setPosition(double x, double y)
{
    position.setCoords(x, y);
}

double Rectangle::getWidth() const
{
    return width;
}

double Rectangle::getLength() const
{
    return length;
}

double Rectangle::getArea() const
{
    return length * width;
}

double Rectangle::getPerimeter() const
{
    return 2 * width + 2 * length;
}

Point Rectangle::getPosition() const
{
    return position;
}


// Square
class Square : public Rectangle
{
public:
    Square(double s) : Rectangle(s, s)
    {
    }

    void setSize(double);
    void setWidth(double) override;
    void setLength(double) override;
};

void Square::setSize(double s)
{
    Rectangle::setLength(s);
    Rectangle::setWidth(s);
}

void Square::setWidth(double s)
{
    Rectangle::setLength(s);
    Rectangle::setWidth(s);
}

void Square::setLength(double s)
{
    Rectangle::setLength(s);
    Rectangle::setWidth(s);
}


// Triangle
class Triangle
{
private:
    double sideA = 1;
    double sideB = 1;
    double sideC = 1;
    Point position;

public:
    Triangle(double a, double b, double c)
    {
        sideA = a;
        sideB = b;
        sideC = c;
    }

    void setSideA(double);
    void setSideB(double);
    void setSideC(double);
    void setPosition(double, double);

    double getSideA() const;
    double getSideB() const;
    double getSideC() const;
    double getPerimeter() const;
    double getArea() const;
    Point getPosition() const;
};

void Triangle::setSideA(double a)
{
    sideA = a;
}

void Triangle::setSideB(double b)
{
    sideB = b;
}

void Triangle::setSideC(double c)
{
    sideC = c;
}

void Triangle::setPosition(double x, double y)
{
    position.setCoords(x, y);
}

double Triangle::getSideA() const
{
    return sideA;
}

double Triangle::getSideB() const
{
    return sideB;
}

double Triangle::getSideC() const
{
    return sideC;
}

double Triangle::getPerimeter() const
{
    return sideA + sideB + sideC;
}

double Triangle::getArea() const
{
    double s = getPerimeter() / 2.0;

    return std::sqrt(
        s * (s - sideA) * (s - sideB) * (s - sideC)
    );
}

Point Triangle::getPosition() const
{
    return position;
}


// Circle
class Circle
{
private:
    double radius = 1;
    Point position;

public:
    Circle(double r)
    {
        radius = r;
    }

    void setRadius(double);
    void setPosition(double, double);

    double getRadius() const;
    double getPerimeter() const;
    double getArea() const;
    Point getPosition() const;
};

void Circle::setRadius(double r)
{
    radius = r;
}

void Circle::setPosition(double x, double y)
{
    position.setCoords(x, y);
}

double Circle::getRadius() const
{
    return radius;
}

double Circle::getPerimeter() const
{
    return 2 * PI * radius;
}

double Circle::getArea() const
{
    return PI * radius * radius;
}

Point Circle::getPosition() const
{
    return position;
}


// Main Program
int main()
{
    std::cout << "Choose a shape:\n";
    std::cout << "1. Triangle\n";
    std::cout << "2. Circle\n";
    std::cout << "3. Square\n";
    std::cout << "4. Rectangle\n";
    std::cout << "Enter choice: ";

    int choice = 0;
    std::cin >> choice;

    double x = 0;
    double y = 0;

    if (choice == 1)
    {
        double a = 0;
        double b = 0;
        double c = 0;

        std::cout << "Enter side a: ";
        std::cin >> a;

        std::cout << "Enter side b: ";
        std::cin >> b;

        std::cout << "Enter side c: ";
        std::cin >> c;

        if (a + b <= c || a + c <= b || b + c <= a) // Used ChatGPT for Triangle Input Verification
        {
            std::cout << "Invalid triangle.\n";
            return 0;
        }

        std::cout << "Enter position x: ";
        std::cin >> x;

        std::cout << "Enter position y: ";
        std::cin >> y;

        Triangle t = Triangle(a, b, c);
        t.setPosition(x, y);

        Point p = t.getPosition();

        std::cout << "\nShape: Triangle" << std::endl;
        std::cout << "Position: (" << p.getX() << ", "
            << p.getY() << ")" << std::endl;
        std::cout << "Perimeter: "
            << t.getPerimeter() << std::endl;
        std::cout << "Area: "
            << t.getArea() << std::endl;
    }

    else if (choice == 2)
    {
        double r = 0;

        std::cout << "Enter radius: ";
        std::cin >> r;

        std::cout << "Enter position x: ";
        std::cin >> x;

        std::cout << "Enter position y: ";
        std::cin >> y;

        Circle c = Circle(r);
        c.setPosition(x, y);

        Point p = c.getPosition();

        std::cout << "\nShape: Circle" << std::endl;
        std::cout << "Position: (" << p.getX() << ", "
            << p.getY() << ")" << std::endl;
        std::cout << "Perimeter: "
            << c.getPerimeter() << std::endl;
        std::cout << "Area: "
            << c.getArea() << std::endl;
    }

    else if (choice == 3)
    {
        double s = 0;

        std::cout << "Enter side length: ";
        std::cin >> s;

        std::cout << "Enter position x: ";
        std::cin >> x;

        std::cout << "Enter position y: ";
        std::cin >> y;

        Square sq = Square(s);
        sq.setPosition(x, y);

        Point p = sq.getPosition();

        std::cout << "\nShape: Square" << std::endl;
        std::cout << "Position: (" << p.getX() << ", "
            << p.getY() << ")" << std::endl;
        std::cout << "Perimeter: "
            << sq.getPerimeter() << std::endl;
        std::cout << "Area: "
            << sq.getArea() << std::endl;
    }

    else if (choice == 4)
    {
        double w = 0;
        double l = 0;

        std::cout << "Enter width: ";
        std::cin >> w;

        std::cout << "Enter length: ";
        std::cin >> l;

        std::cout << "Enter position x: ";
        std::cin >> x;

        std::cout << "Enter position y: ";
        std::cin >> y;

        Rectangle r = Rectangle(w, l);
        r.setPosition(x, y);

        Point p = r.getPosition();

        std::cout << "\nShape: Rectangle" << std::endl;
        std::cout << "Position: (" << p.getX() << ", "
            << p.getY() << ")" << std::endl;
        std::cout << "Perimeter: "
            << r.getPerimeter() << std::endl;
        std::cout << "Area: "
            << r.getArea() << std::endl;
    }

    else
    {
        std::cout << "Invalid choice.\n";
    }

    return 0;
}