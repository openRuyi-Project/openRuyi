# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-gcp-metadata
Version:        8.1.2
Release:        %autorelease
Summary:        Get the metadata from a Google Cloud Platform environment
License:        Apache-2.0
URL:            https://github.com/googleapis/google-cloud-node-core
VCS:            git:https://github.com/googleapis/google-cloud-node-core.git
#!RemoteAsset:  sha256:6be7a54001adaf691f64a4e85d7b3304d22349e42bf3dc48338768796abfe6eb
Source0:        https://registry.npmjs.org/gcp-metadata/-/gcp-metadata-8.1.2.tgz
Provides:       npm(gcp-metadata) = 8.1.2
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(gaxios) = 7.3.1
BuildRequires:  npm(google-logging-utils) = 1.1.3
BuildRequires:  npm(json-bigint) = 1.0.0
Requires:       npm(gaxios) = 7.3.1
Requires:       npm(google-logging-utils) = 1.1.3
Requires:       npm(json-bigint) = 1.0.0

%description
Get the metadata from a Google Cloud Platform environment

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/gcp-metadata/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/gcp-metadata/package.json

%files
%{_prefix}/lib/node_modules/gcp-metadata

%changelog
%autochangelog
