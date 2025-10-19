Name:           dns-root-data
Version:        2025080400
Release:        %autorelease
Summary:        DNS root hints and DNSSEC trust anchor

License:        MIT
URL:            https://data.iana.org/root-anchors/
VCS:            https://salsa.debian.org/dns-team/dns-root-data.git
Source0:        2025080400 

BuildRequires:  perl
BuildRequires:  perl(Net::DNS)
BuildRequires:  perl(DateTime::Format::RFC3339)
BuildRequires:  perl(DateTime)
BuildRequires:  openssl
#Requires:       

%description
This package contains various root zone related data as published
by IANA to be used by various DNS software as a common source
of DNS root zone data, namely:
 * Root Hints (root.hints)
 * Root Trust Anchors (root.key, root.ds)

%prep
%autosetup


%build
./parse-root-anchors

%install
mkdir -p %{_buildrootdir}%{_datadir}/%{name}
install -p -m 0644 root.{hints,hints.sig,root-anchors.p7s,root-anchors.xml} \
	%{_buildrootdir}%{_datadir}/%{name}
install -p -m 0644 root.{key,ds} %{_buildrootdir}%{_datadir}/%{name}


%files
%license debian/copyright
%doc debian/README.Debian
%{_datadir}/%{name}/



%changelog
%autochangelog
