# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-client-ui-secret-mask
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Web display masking for recognized credentials in sent user text
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:c3aab7f8d34881eaad8d0af8bf6a52114b654a6748b276c05c2a0da4639bf079
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-client-ui-secret-mask/-/dsh-client-ui-secret-mask-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-client-ui-secret-mask) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Web display masking for recognized credentials in sent user text

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-ui-secret-mask/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-ui-secret-mask/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-ui-secret-mask

%changelog
%autochangelog
