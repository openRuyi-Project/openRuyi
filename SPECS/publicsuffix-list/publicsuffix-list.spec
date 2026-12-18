# SPDX-FileCopyrightText: (C) 2025 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2025 openRuyi Project Contributors
# SPDX-FileContributor: Zheng Junjie <zhengjunjie@iscas.ac.cn>
# SPDX-FileContributor: yyjeqhc <jialin.oerv@isrc.iscas.ac.cn>
# SPDX-FileContributor: misaka00251 <liuxin@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global psl_dir %{_datadir}/publicsuffix
# VERSION and COMMIT from https://publicsuffix.org/list/public_suffix_list.dat
%global commit d55ac0cfb7319178f9a0fa26a12a5d259a553226
%global published 2026-12-17_07-21-38_UTC

Name:           publicsuffix-list
Version:        20261217
Release:        %autorelease
Summary:        Cross-vendor public domain suffix database
License:        MPL-2.0 AND CC0-1.0
URL:            https://publicsuffix.org/
VCS:            git:https://github.com/publicsuffix/list
#!RemoteAsset:  sha256:a3e13bb8599c1ca135a06d46e88d9c3ecda624112ffe389bd99e5b78219d40c7
Source0:        https://github.com/publicsuffix/list/archive/%{commit}.tar.gz
BuildArch:      noarch

%description
The Public Suffix List is a cross-vendor initiative to provide an accurate list
of domain name suffixes. Web clients use this list to restrict where cookies
may be set, protecting users from cross-site tracking.

%prep
%autosetup -n list-%{commit}

# Reproduce the website's two release lines without using the build clock.
# https://github.com/publicsuffix/publicsuffix.org/blob/main/.github/workflows/deploy-site.yaml
awk '/^\/\/ Instructions on pulling/ {
    print "// VERSION: %{published}"
    print "// COMMIT: %{commit}"
    print ""
} { print }' public_suffix_list.dat > published.dat
# libpsl uses the source mtime when selecting newer data.
touch -r public_suffix_list.dat published.dat

%install
install -Dpm0644 published.dat %{buildroot}%{psl_dir}/public_suffix_list.dat
install -pm0644 tests/test_psl.txt %{buildroot}%{psl_dir}/
install -pm0644 LICENSE %{buildroot}%{psl_dir}/index.txt
ln -s public_suffix_list.dat %{buildroot}%{psl_dir}/effective_tld_names.dat

%check
# Check against the published snapshot at https://publicsuffix.org/list/public_suffix_list.dat.
cd %{buildroot}%{psl_dir}
echo '8381fcca6b8704cb38e6c226af39684fd2e0b44ed6ffc82d59de4713c08b2b58  public_suffix_list.dat' | sha256sum -c -
test -r effective_tld_names.dat
test -s test_psl.txt

%files
%dir %{psl_dir}
%license %{psl_dir}/index.txt
%{psl_dir}/effective_tld_names.dat
%{psl_dir}/public_suffix_list.dat
%{psl_dir}/test_psl.txt

%changelog
%autochangelog
