# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-form-data-encoder
Version:        4.1.0
Release:        %autorelease
Summary:        Encode FormData content into the multipart/form-data format
License:        MIT
URL:            octet-stream/form-data-encoder
VCS:            git:octet-stream/form-data-encoder.git
#!RemoteAsset:  sha256:a2cae83a71779ccd7d6662b4a2f0e056c663320627734985a35f974576da979c
Source0:        https://registry.npmjs.org/form-data-encoder/-/form-data-encoder-4.1.0.tgz
Provides:       npm(form-data-encoder) = 4.1.0
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
Encode FormData content into the multipart/form-data format

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/form-data-encoder/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/form-data-encoder/package.json

%files
%{_prefix}/lib/node_modules/form-data-encoder

%changelog
%autochangelog
