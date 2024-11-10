%global forgeurl https://salsa.debian.org/dns-team/dns-root-data

Name:           dns-root-data
Version:        2024071800
Release:        1%{?dist}
Summary:        DNS root hints and DNSSEC trust anchor

License:        MIT
URL:            https://data.iana.org/root-anchors/
VCS:            git:%{forgeurl}
Source0:        %{forgeurl}/-/archive/v%{version}/%{name}-v%{version}.tar.bz2

BuildRequires:  ldns-utils
BuildRequires:  unbound-anchor
BuildRequires:  openssl
BuildRequires:  gnupg2
BuildRequires:  xml2
BuildArch:      noarch

%description
DNS root hints and DNSSEC trust anchor
This package contains various root zone related data as published
by IANA to be used by various DNS software as a common source
of DNS root zone data, namely:

* Root Hints (root.hints)
* Root Trust Anchors (root.key, root.ds)


%prep
%autosetup -n %{name}-v%{version}


%build
# Verify root-anchors.xml using OpenSSL
openssl smime -verify -content signed-file -CAfile icannbundle.pem -inform DER -in root-anchors.p7s -content root-anchors.xml -out /dev/null

# Verify root.hints
gpgv --keyring `pwd`/registry-admin.key root.hints.sig root.hints

# Create the DS records from the validated root-anchors.xml
./parse-root-anchors.sh < root-anchors.xml | sort -k 4 -n > root-anchors.ds

# Create the DS records from the DNSKEY records
/usr/bin/ldns-key2ds -n -2 root.key | cut --fields=1,3- --output-delimiter=' ' | sort -k 4 -n > root-dns.ds

# Keep the DS records from root-anchors.xml which had a corresponding
# DNSKEY record in the live DNS.
comm root-anchors.ds root-dns.ds -12 > root.ds

%install
mkdir -p %{buildroot}%{_datadir}/%{name}/
install -p -m644 root.ds %{buildroot}%{_datadir}/%{name}/
install -p -m644 root.key %{buildroot}%{_datadir}/%{name}/
install -p -m644 root.hints %{buildroot}%{_datadir}/%{name}/
install -p -m644 root-anchors.xml %{buildroot}%{_datadir}/%{name}/


%files
%license debian/copyright
%{_datadir}/%{name}/root.ds
%{_datadir}/%{name}/root.key
%{_datadir}/%{name}/root.hints
%{_datadir}/%{name}/root-anchors.xml



%changelog
* Sun Nov 10 2024 Petr Menšík <pemensik@redhat.com>
- Initial spec converted from Debian package
