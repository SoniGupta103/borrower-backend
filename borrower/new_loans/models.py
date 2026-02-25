from django.db import models
#----------------------------
#Personal Loan
#----------------------------
class PersonalLoanApplication(models.Model):

    # Basic Details
    full_name = models.CharField(max_length=200)
    email = models.EmailField()
    phone = models.CharField(max_length=15)

    # Address Details
    address = models.TextField()
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    pincode = models.CharField(max_length=10)

    # Employment & Loan Details
    occupation = models.CharField(max_length=100)
    monthly_income = models.DecimalField(max_digits=10, decimal_places=2)
    loan_amount = models.DecimalField(max_digits=12, decimal_places=2)
    loan_purpose = models.TextField()

    # Document Upload
    pan_card = models.FileField(upload_to="personal_loan_docs/pan/")
    aadhar_card = models.FileField(upload_to="personal_loan_docs/aadhar/")
    income_proof = models.FileField(upload_to="personal_loan_docs/income/")
    itr_last_year = models.FileField(upload_to="personal_loan_docs/itr/")
    bank_statement = models.FileField(upload_to="personal_loan_docs/bank statment/")
    employment_proof = models.FileField(upload_to="personal_loan_docs/Employmnet Proof/")
    salary_slip = models.FileField(upload_to="personal_loan_docs/Salary Slip/")
 
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.full_name
#----------------------------------
#Business Loan
#----------------------------------
from django.db import models


class BusinessLoanApplication(models.Model):

    # Basic Details
    full_name = models.CharField(max_length=200)
    email = models.EmailField()
    phone = models.CharField(max_length=15)

    # Address Details
    address = models.TextField()
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    pincode = models.CharField(max_length=10)

    # Employment & Loan Details
    occupation = models.CharField(max_length=100)
    monthly_income = models.DecimalField(max_digits=10, decimal_places=2)
    loan_amount = models.DecimalField(max_digits=12, decimal_places=2)
    loan_purpose = models.TextField()

    # Document Upload
    pan_card = models.FileField(upload_to="business_loan_docs/pan/")
    aadhar_card = models.FileField(upload_to="business_loan_docs/aadhar/")
    income_proof = models.FileField(upload_to="business_loan_docs/income/")
    itr_last_year = models.FileField(upload_to="business_loan_docs/itr/")
    business_registrartion_documents = models.FileField(upload_to="business_loan_docs/Business Registration documents/")
    gst_returns = models.FileField(upload_to="business_loan_docs/GST Returns/")
    bank_statement = models.FileField(upload_to="business_loan_docs/bank statment/")
    finanical_statments = models.FileField(upload_to="business_loan_docs/Finanical Statment/")

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.full_name
#----------------------------
#Education Loan
#----------------------------
from django.db import models


class EducationLoanApplication(models.Model):

    # Basic Details
    full_name = models.CharField(max_length=200)
    email = models.EmailField()
    phone = models.CharField(max_length=15)

    # Address Details
    address = models.TextField()
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    pincode = models.CharField(max_length=10)

    # Employment & Loan Details
    occupation = models.CharField(max_length=100)
    monthly_income = models.DecimalField(max_digits=10, decimal_places=2)
    loan_amount = models.DecimalField(max_digits=12, decimal_places=2)
    loan_purpose = models.TextField()

    # Document Upload
    pan_card = models.FileField(upload_to="education_loan_docs/pan/")
    aadhar_card = models.FileField(upload_to="education_loan_docs/aadhar/")
    income_proof = models.FileField(upload_to="education_loan_docs/income/")
    itr_last_year = models.FileField(upload_to="education_loan_docs/itr/")
    admission_letter = models.FileField(upload_to="education_loan_docs/Admission Letter/")
    fee_structure = models.FileField(upload_to="education_loan_docs/Fee Structure/")
    academic_records = models.FileField(upload_to="education_loan-docs/Academic Records/")
    income_proof = models.FileField(upload_to="education_loan-docs/Income proof of co-applicant/")
    collateral_documents = models.FileField(upload_to="education_loan-docs/Collateral Documents/")

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.full_name} - Education Loan"
#-------------------------
# Consumer Durable Loan
#-----------------------------
from django.db import models
class ConsumerDurableLoanApplication(models.Model):
    full_name = models.CharField(max_length=200)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    address = models.TextField()
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    pincode = models.CharField(max_length=10)
    occupation = models.CharField(max_length=100)
    monthly_income = models.DecimalField(max_digits=10, decimal_places=2)
    loan_amount = models.DecimalField(max_digits=12, decimal_places=2)
    loan_purpose = models.TextField()
    pan_card = models.FileField(upload_to="consumer_durable_docs/pan/")
    aadhar_card = models.FileField(upload_to="consumer_durable_docs/aadhar/")
    income_proof = models.FileField(upload_to="consumer_durable_docs/income/")
    itr_last_year = models.FileField(upload_to="consumer_durable_docs/itr/")
    bank_statement = models.FileField(upload_to="consumer_loan_docs/bank statment/")
    invoice_product = models.FileField(upload_to="consumer_loan_docs/Invoice of Product/")
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return f"{self.full_name} - Consumer Durable Loan"
#------------------------
#Gold Loan
#--------------------------
from django.db import models


class GoldLoanApplication(models.Model):

    # Basic Details
    full_name = models.CharField(max_length=200)
    email = models.EmailField()
    phone = models.CharField(max_length=15)

    # Address Details
    address = models.TextField()
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    pincode = models.CharField(max_length=10)

    # Employment & Loan Details
    occupation = models.CharField(max_length=100)
    monthly_income = models.DecimalField(max_digits=10, decimal_places=2)
    loan_amount = models.DecimalField(max_digits=12, decimal_places=2)
    loan_purpose = models.TextField()

    # Document Upload
    pan_card = models.FileField(upload_to="gold_loan_docs/pan/")
    aadhar_card = models.FileField(upload_to="gold_loan_docs/aadhar/")
    income_proof = models.FileField(upload_to="gold_loan_docs/income/")
    itr_last_year = models.FileField(upload_to="gold_loan_docs/itr/")
    gold_ornaments = models.FileField(upload_to="gold_loan_docs/Gold Ornaments/")
    address_proof = models.FileField(upload_to="gold_loan_docs/Address Proof/")

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.full_name} - Gold Loan"
#---------------------------------
#Loan Against Property
#---------------------------------
from django.db import models
class LoanAgainstPropertyApplication(models.Model):
    full_name = models.CharField(max_length=200)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    address = models.TextField()
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    pincode = models.CharField(max_length=10)
    occupation = models.CharField(max_length=100)
    monthly_income = models.DecimalField(max_digits=10, decimal_places=2)
    loan_amount = models.DecimalField(max_digits=12, decimal_places=2)
    loan_purpose = models.TextField()
    pan_card = models.FileField(upload_to="lap_docs/pan/")
    aadhar_card = models.FileField(upload_to="lap_docs/aadhar/")
    income_proof = models.FileField(upload_to="lap_docs/income/")
    itr_last_year = models.FileField(upload_to="lap_docs/itr/")
    property_papers = models.FileField(upload_to="lap_docs/property_papers/", null=True, blank=True)
    title_deed = models.FileField(upload_to="lap_docs/title_deed/", null=True, blank=True)
    valuation_report = models.FileField(upload_to="lap_docs/valuation_report/", null=True, blank=True)
    income_proof = models.FileField(upload_to="lap_docs/income_proof/", null=True, blank=True)
    bank_statements = models.FileField(upload_to="lap_docs/bank_statements/", null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.full_name} - Loan Against Property"
#--------------------------
# Vehicle loan
#---------------------------
from django.db import models


class VehicleLoanApplication(models.Model):

    # Basic Details
    full_name = models.CharField(max_length=200)
    email = models.EmailField()
    phone = models.CharField(max_length=15)

    # Address Details
    address = models.TextField()
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    pincode = models.CharField(max_length=10)

    # Employment & Loan Details
    occupation = models.CharField(max_length=100)
    monthly_income = models.DecimalField(max_digits=10, decimal_places=2)
    loan_amount = models.DecimalField(max_digits=12, decimal_places=2)
    loan_purpose = models.TextField()

    # Document Upload
    pan_card = models.FileField(upload_to="vehicle_loan_docs/pan/")
    aadhar_card = models.FileField(upload_to="vehicle_loan_docs/aadhar/")
    income_proof = models.FileField(upload_to="vehicle_loan_docs/income/")
    itr_last_year = models.FileField(upload_to="vehicle_loan_docs/itr/")
    driving_license = models.FileField(upload_to="vehicle_loan_docs/driving_license/", null=True, blank=True)
    income_proof = models.FileField(upload_to="vehicle_loan_docs/income_proof/", null=True, blank=True)
    vehicle_quotation = models.FileField(upload_to="vehicle_loan_docs/vehicle_quotation/", null=True, blank=True)


    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.full_name} - Vehicle Loan"
#------------------------------
# Loan Against Securities
#--------------------------------
from django.db import models


class LoanAgainstSecuritiesApplication(models.Model):

    # Basic Details
    full_name = models.CharField(max_length=200)
    email = models.EmailField()
    phone = models.CharField(max_length=15)

    # Address Details
    address = models.TextField()
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    pincode = models.CharField(max_length=10)

    # Employment & Loan Details
    occupation = models.CharField(max_length=100)
    monthly_income = models.DecimalField(max_digits=10, decimal_places=2)
    loan_amount = models.DecimalField(max_digits=12, decimal_places=2)
    loan_purpose = models.TextField()

    # Document Upload
    pan_card = models.FileField(upload_to="las_docs/pan/", null=True, blank=True)
    aadhar_card = models.FileField(upload_to="las_docs/aadhar/",null=True, blank=True)
    income_proof = models.FileField(upload_to="las_docs/income/", null=True, blank=True)
    itr_last_year = models.FileField(upload_to="las_docs/itr/", null=True, blank=True)
    demat_account_statements = models.FileField(upload_to="las_docs/demat_statements/", null=True, blank=True)
    securities_pledge_agreement = models.FileField(upload_to="las_docs/pledge_agreement/", null=True, blank=True)
    bank_statements = models.FileField(upload_to="las_docs/bank_statements/", null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.full_name} - Loan Against Securities"
#-------------------------------------
# Supply Chain Financing
#-------------------------------------
from django.db import models


class SupplyChainFinancingApplication(models.Model):

    # Basic Details
    full_name = models.CharField(max_length=200)
    email = models.EmailField()
    phone = models.CharField(max_length=15)

    # Address Details
    address = models.TextField()
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    pincode = models.CharField(max_length=10)

    # Employment & Loan Details
    occupation = models.CharField(max_length=100)
    monthly_income = models.DecimalField(max_digits=12, decimal_places=2)
    loan_amount = models.DecimalField(max_digits=14, decimal_places=2)
    loan_purpose = models.TextField()

    # Document Uploads
    pan_card = models.FileField(upload_to="scf_docs/pan/", null=True, blank=True)
    aadhar_card = models.FileField(upload_to="scf_docs/aadhar/",null=True, blank=True)
    income_proof = models.FileField(upload_to="scf_docs/income_proof/", null=True, blank=True)
    itr_last_year = models.FileField(upload_to="scf_docs/itr/", null=True, blank=True)
    gst_returns = models.FileField(upload_to="scf_docs/gst_returns/", null=True, blank=True)
    invoices = models.FileField(upload_to="scf_docs/invoices/", null=True, blank=True)
    buyer_supplier_agreements = models.FileField(upload_to="scf_docs/agreements/", null=True, blank=True)
    bank_statements = models.FileField(upload_to="scf_docs/bank_statements/", null=True, blank=True)
    business_financials = models.FileField(upload_to="scf_docs/business_financials/", null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.full_name} - Supply Chain Financing"
