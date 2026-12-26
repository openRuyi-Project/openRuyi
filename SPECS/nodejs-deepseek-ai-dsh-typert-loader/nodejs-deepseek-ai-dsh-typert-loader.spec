# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-typert-loader
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Loader integration for generated Typert package contributions
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:d1682fb72ef27eea55553f261ba34cd93a82c88fba74ba5bb437c0a5defb1520
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-typert-loader/-/dsh-typert-loader-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-typert-loader) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/schemastery) = 3.20.1
BuildRequires:  npm(@deepseek-ai/cordis-plugin-loader) = 1.2.1
BuildRequires:  npm(@deepseek-ai/dsh-typert-registry) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/schemastery) = 3.20.1
Requires:       npm(@deepseek-ai/cordis-plugin-loader) = 1.2.1
Requires:       npm(@deepseek-ai/dsh-typert-registry) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Loader integration for generated Typert package contributions

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-typert-loader/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-typert-loader/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-typert-loader

%changelog
%autochangelog
