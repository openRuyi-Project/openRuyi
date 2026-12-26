# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-experimental-inspector
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Experimental cross-realm CDP hub for Host debugging and Client Runtime inspection
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:38b1ef3d4d50b700385a0c1c18986d065031deabebd923933a51702c64dbde4f
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-experimental-inspector/-/dsh-experimental-inspector-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-experimental-inspector) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/dsh-app-boot) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-util-crypto) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/schemastery) = 3.20.1
BuildRequires:  npm(open) = 11.0.4
BuildRequires:  npm(serve-static) = 2.2.1
BuildRequires:  npm(ws) = 8.21.3
BuildRequires:  npm(yaml) = 2.9.1
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
BuildRequires:  npm(@deepseek-ai/dsh-error) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-app-boot) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-util-crypto) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/schemastery) = 3.20.1
Requires:       npm(open) = 11.0.4
Requires:       npm(serve-static) = 2.2.1
Requires:       npm(ws) = 8.21.3
Requires:       npm(yaml) = 2.9.1
Requires:       npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/dsh-error) = 0.3.0-rc.5

%description
Experimental cross-realm CDP hub for Host debugging and Client Runtime inspection

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-experimental-inspector/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-experimental-inspector/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-experimental-inspector

%changelog
%autochangelog
